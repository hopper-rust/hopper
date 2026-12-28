//! How much of a jar Hopper reads. A jar can come from anyone, and a small one can unpack to more than
//! the memory holds, use one name 65,000 times or take hours to open. So everything read from a jar and
//! from the jars inside it is counted here. Once a limit is passed nothing more is read, and
//! [`Limits::check`] says which one: there is never a report on part of a jar.

use std::cell::Cell;
use std::io::{Error, Read, Result, Seek, SeekFrom};
use zip::ZipArchive;

/// The most one class, language file or license may unpack to. The largest seen: 0.8 MB.
pub(crate) const MAX_FILE: u64 = 8 << 20;
/// The most the names of one class may add up to, counted like [`Limits::names`]: they are all in
/// memory at once. The most seen: 1.4 MB.
const MAX_CLASS_NAMES: u64 = 16 << 20;
/// The most one metadata file may unpack to, and how much of a manifest is read. The largest seen: 10 KB.
const MAX_METADATA: u64 = 64 << 10;
/// The most tables and lists a TOML file may nest in one another. Each level takes stack to read, and the
/// parser limits the parts of a key and the tables in a value only apart. The most seen: 3.
const MAX_NESTING: usize = 16;
/// The most one name, comment or extra field in a jar's list of files may take. The time to read an extra
/// field grows with the square of its size, and a name can triple when it is decoded: one over 64 KB can't
/// be written again.
const MAX_FIELD: usize = 4 << 10;

/// What is left of each limit for one jar, in bytes.
pub(crate) struct Limits {
    /// For the lists of files, which opening a jar reads.
    pub list: Cell<u64>,
    /// For the files in it, counted rather than in bytes: opening each takes time, even an empty one.
    pub files: Cell<u64>,
    /// For everything else read from a jar, or what it unpacks to when that is more.
    pub unpacked: Cell<u64>,
    /// For metadata files. Parsed, they can take 500 times their size.
    pub metadata: Cell<u64>,
    /// For the names in classes, each counted as often as it is used.
    pub names: Cell<u64>,
    /// The same, for the class being read.
    class_names: Cell<u64>,
    /// For the names that go into the report, each counted once.
    pub report: Cell<u64>,
    opening: Cell<bool>,
    /// What is too much, once something is.
    passed: Cell<Option<&'static str>>,
}

impl Default for Limits {
    fn default() -> Self {
        Self {
            list: Cell::new(16 << 20),
            files: Cell::new(100_000),
            unpacked: Cell::new(256 << 20),
            metadata: Cell::new(256 << 10),
            names: Cell::new(512 << 20),
            class_names: Cell::new(MAX_CLASS_NAMES),
            report: Cell::new(4 << 20),
            opening: Cell::new(false),
            passed: Cell::new(None),
        }
    }
}

impl Limits {
    /// An error once a limit is passed: what was read until then isn't the whole jar.
    pub fn check(&self) -> std::result::Result<(), String> {
        self.passed.get().map_or(Ok(()), |what| Err(format!("this jar is more than Hopper reads: {what}")))
    }

    /// Passes a limit that isn't counted here.
    pub fn stop(&self, what: &'static str) {
        if self.passed.get().is_none() {
            self.passed.set(Some(what));
        }
    }

    /// Takes `cost` off `left`. False from the first time any limit is passed.
    fn take(&self, left: &Cell<u64>, cost: u64, what: &'static str) -> bool {
        if self.passed.get().is_none() {
            match left.get().checked_sub(cost) {
                Some(rest) => left.set(rest),
                None => self.passed.set(Some(what)),
            }
        }
        self.passed.get().is_none()
    }

    /// Counts bytes read from a jar or unpacked.
    fn read(&self, bytes: usize) -> Result<()> {
        let (left, what) = match self.opening.get() {
            true => (&self.list, "its list of files is too long, or missing"),
            false => (&self.unpacked, "it unpacks to too much"),
        };
        if self.take(left, bytes as u64, what) { Ok(()) } else { Err(self.error()) }
    }

    fn error(&self) -> Error {
        Error::other(self.check().err().unwrap_or_default())
    }

    /// Checks a zip64 end record as the zip reader reads it: it then makes room for as many files, and as
    /// long a field, as the record states.
    fn end_record(&self, block: &[u8]) {
        if block.len() != 56 || !block.starts_with(b"PK\x06\x06") {
            return;
        }
        let number = |at: usize| block[at..at + 8].iter().rev().fold(0, |n, &byte| n << 8 | u64::from(byte));
        if number(32) > self.files.get() {
            self.passed.set(Some("it has too many files"));
        } else if number(4) > 44 + MAX_FIELD as u64 {
            self.passed.set(Some("its list of files has too long a field"));
        }
    }

    /// Opens a jar. Its list of files has its own limit: the zip reader keeps every file of it in
    /// memory, and tries a list it can't read again from each place that looks like an end.
    pub fn open<R: Read + Seek>(&self, jar: R) -> std::result::Result<ZipArchive<Counted<'_, R>>, String> {
        self.opening.set(true);
        let zip = ZipArchive::new(Counted { jar, limits: self });
        self.opening.set(false);
        self.check()?;
        let zip = zip.map_err(|e| format!("not a jar: {e}"))?;
        self.take(&self.files, zip.len() as u64, "it has too many files");
        self.check()?;
        Ok(zip)
    }

    /// An entry of a jar, unpacked, when it is at most `max` bytes. What the jar states as its size
    /// isn't trusted, and an entry that turns out broken counts too. Its packed bytes are counted as they
    /// are read, so only what unpacking adds is counted here: a bundled jar isn't counted twice.
    pub fn unpack(&self, entry: impl Read, max: u64) -> Result<Vec<u8>> {
        let mut bytes = Vec::new();
        let left = self.unpacked.get();
        let read = entry.take(max.min(left) + 1).read_to_end(&mut bytes);
        let packed = left - self.unpacked.get();
        self.read(bytes.len().saturating_sub(packed as usize))?;
        if bytes.len() as u64 > max {
            self.passed.set(Some("one of its files is too long"));
            return Err(self.error());
        }
        read.map(|_| bytes)
    }

    /// The metadata file `name` of a jar, unpacked. Only the top of a manifest, where the version is: a
    /// signed jar's lists every file.
    pub fn metadata(&self, name: &str, entry: impl Read) -> Result<Vec<u8>> {
        let most = if name == "META-INF/MANIFEST.MF" { MAX_METADATA } else { MAX_METADATA + 1 };
        let left = self.metadata.get();
        let bytes = self.unpack(entry.take(most.min(left + 1)), MAX_METADATA)?;
        if !self.take(&self.metadata, bytes.len() as u64, "its metadata and that of the jars in it are too long together") {
            return Err(self.error());
        }
        if name.ends_with(".toml") && toml_nesting(&bytes) > MAX_NESTING {
            self.passed.set(Some("its metadata nests too deeply"));
            return Err(self.error());
        }
        Ok(bytes)
    }

    /// Starts on the names of a class.
    pub fn class(&self) {
        self.class_names.set(MAX_CLASS_NAMES);
    }

    /// Counts a use of a name in a class; false once there are too many.
    pub fn name(&self, name: &str) -> bool {
        let what = "its classes use too many names";
        self.take(&self.class_names, cost(name.len()), what) && self.take(&self.names, cost(name.len()), what)
    }

    /// Counts a name for the report; false once there are too many.
    pub fn report(&self, length: usize) -> bool {
        self.take(&self.report, cost(length), "it has too many names for a report")
    }
}

/// What a name takes in memory: its letters, and about 64 bytes to keep them.
fn cost(length: usize) -> u64 {
    length as u64 + 64
}

/// How deep the tables and lists of a TOML file nest: each level takes a `.`, `{` or `[` outside strings
/// and comments. Counted without parsing, and right up to the first thing the parser would stop at.
fn toml_nesting(toml: &[u8]) -> usize {
    // The level outside each open bracket, the level of the last table header, and the level here.
    let (mut open, mut table, mut level, mut deepest) = (Vec::new(), 0, 0, 0);
    let (mut header, mut line_start, mut at) = (false, true, 0);
    while let Some(&c) = toml.get(at) {
        at += 1;
        match c {
            b'#' => at += toml[at..].iter().take_while(|&&c| c != b'\n').count(),
            b'"' | b'\'' => at = string_end(toml, at, c),
            b'[' | b'{' => {
                if c == b'[' && line_start && open.is_empty() {
                    (header, table, level) = (true, 0, 0);
                }
                open.push(level);
                level += 1;
            }
            b']' | b'}' => {
                if header {
                    table = table.max(level);
                }
                level = open.pop().unwrap_or(level);
            }
            b'.' => level += 1,
            b',' => level = open.last().map_or(level, |outside| outside + 1),
            b'\n' if open.is_empty() => (header, level) = (false, table),
            _ => {}
        }
        line_start = c == b'\n' || (line_start && c.is_ascii_whitespace());
        deepest = deepest.max(level);
    }
    deepest
}

/// Where the string that the `quote` before `at` opens ends.
fn string_end(toml: &[u8], mut at: usize, quote: u8) -> usize {
    let long = toml[at..].starts_with(&[quote; 2]);
    at += if long { 2 } else { 0 };
    while let Some(&c) = toml.get(at) {
        if c == b'\\' && quote == b'"' {
            at += 1;
        } else if c == quote && !long {
            return at + 1;
        } else if toml[at..].starts_with(&[quote; 3]) {
            // Up to two more quotes right before the end belong to the string.
            return at + toml[at..].iter().take_while(|&&c| c == quote).count();
        }
        at += 1;
    }
    toml.len()
}

/// A jar, with everything read from it counted.
pub(crate) struct Counted<'a, R> {
    jar: R,
    limits: &'a Limits,
}

impl<R: Read> Read for Counted<'_, R> {
    fn read(&mut self, buf: &mut [u8]) -> Result<usize> {
        if self.limits.opening.get() && buf.len() > MAX_FIELD {
            self.limits.passed.set(Some("its list of files has too long a field"));
            return Err(self.limits.error());
        }
        let bytes = self.jar.read(buf)?;
        if self.limits.opening.get() {
            self.limits.end_record(&buf[..bytes]);
        }
        self.limits.read(bytes)?;
        Ok(bytes)
    }
}

impl<R: Seek> Seek for Counted<'_, R> {
    fn seek(&mut self, to: SeekFrom) -> Result<u64> {
        self.jar.seek(to)
    }

    fn stream_position(&mut self) -> Result<u64> {
        self.jar.stream_position()
    }
}

/// A jar entry's name. One that says it is UTF-8 and isn't is still named, with marks for the
/// bytes that can't be read, so nothing is passed over for its name.
pub(crate) fn entry_name<R: Read + ?Sized>(file: &zip::read::ZipFile<'_, R>) -> String {
    file.name().map_or_else(|_| String::from_utf8_lossy(file.name_raw()).into_owned(), |n| n.into_owned())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_file_is_only_read_up_to_the_limit() {
        let limits = Limits::default();
        assert_eq!(limits.unpack(&[7; 10][..], 10).unwrap(), [7; 10]);
        assert!(limits.check().is_ok());
        assert!(limits.unpack(std::io::repeat(0), 10).is_err());
        // From then on nothing is read.
        assert!(limits.unpack(&[7; 10][..], 10).is_err() && !limits.name("a") && limits.check().is_err());
    }

    #[test]
    fn files_and_names_count_together() {
        let limits = Limits::default();
        limits.unpacked.set(25);
        assert!(limits.unpack(&[7; 10][..], 10).is_ok() && limits.unpack(&[7; 10][..], 10).is_ok());
        assert!(limits.unpack(&[7; 10][..], 10).is_err());

        let limits = Limits::default();
        limits.names.set(2 * cost(4));
        limits.class();
        assert!(limits.name("same"));
        limits.class();
        assert!(limits.name("same") && !limits.name("same"));
    }

    #[test]
    fn one_class_has_a_limit_of_its_own() {
        let limits = Limits::default();
        let long = "n".repeat(MAX_CLASS_NAMES as usize / 2);
        for _ in 0..3 {
            limits.class();
            assert!(limits.name(&long));
        }
        assert!(!limits.name(&long));
    }

    #[test]
    fn the_list_of_files_has_limits() {
        let jar_with = |name: &str, comment: &str, extra: usize| {
            let mut out = zip::ZipWriter::new(std::io::Cursor::new(Vec::new()));
            let mut options = zip::write::FileOptions::<zip::write::ExtendedFileOptions>::default();
            options.add_extra_field(0xFAFA, vec![0; extra], true).unwrap();
            out.start_file(name, options).unwrap();
            out.start_file("b", zip::write::SimpleFileOptions::default()).unwrap();
            out.set_comment(comment).unwrap();
            out.finish().unwrap()
        };
        let jar = |name: &str, comment: &str| jar_with(name, comment, 0);
        let open = |jar, files| {
            let limits = Limits::default();
            limits.files.set(files);
            limits.open(jar).map(|zip| zip.len())
        };
        assert_eq!(open(jar("a", "short"), 2), Ok(2));
        assert!(open(jar("a", ""), 1).unwrap_err().contains("too many files"));
        assert!(open(jar(&"a".repeat(MAX_FIELD + 1), ""), 2).unwrap_err().contains("too long a field"));
        assert!(open(jar("a", &"c".repeat(MAX_FIELD + 1)), 2).unwrap_err().contains("too long a field"));
        assert_eq!(open(jar_with("a", "", MAX_FIELD / 2), 2), Ok(2));
        assert!(open(jar_with("a", "", MAX_FIELD + 1), 2).unwrap_err().contains("too long a field"));
    }

    #[test]
    fn a_zip64_end_record_is_checked_before_room_is_made() {
        // A jar of no files whose end record states `files`, with a field of `extra` bytes.
        let jar = |files: u64, extra: usize| {
            let number = u64::to_le_bytes;
            // The zip reader only believes a count that there is room for.
            let mut out = vec![0; files as usize * 47];
            let end = out.len() as u64;
            out.extend(b"PK\x06\x06");
            out.extend(number(44 + extra as u64));
            out.extend([45, 0, 45, 0, 0, 0, 0, 0, 0, 0, 0, 0]);
            out.extend([number(files), number(files), number(0), number(files)].concat());
            out.extend(vec![0; extra]);
            out.extend(b"PK\x06\x07\0\0\0\0");
            out.extend(number(end));
            out.extend([1, 0, 0, 0]);
            out.extend(b"PK\x05\x06\0\0\0\0");
            out.extend([0xFF; 12]);
            out.extend([0, 0]);
            std::io::Cursor::new(out)
        };
        let open = |jar| Limits::default().open(jar).map(|zip| zip.len());
        assert_eq!(open(jar(0, 0)), Ok(0));
        assert!(open(jar(100_001, 0)).unwrap_err().contains("too many files"));
        assert!(open(jar(0, MAX_FIELD + 1)).unwrap_err().contains("too long a field"));
    }

    #[test]
    fn counts_how_deep_toml_nests() {
        let nests = |toml: &str| toml_nesting(toml.as_bytes());
        assert_eq!(nests("a=1\nb=2"), 0);
        assert_eq!(nests("[[dependencies.demo]]\nmodId=\"a.b.c\" # x.y.{[\n[[mods]]\nv='{{{'"), 3);
        assert_eq!(nests("[a.b]\nc.d={e.f=[[1.5], {}]}\ng=1"), 8);
        assert_eq!(nests("a=[\n{b=1},\n{c=1},\n{d=1},\n]"), 2);
        // What is in a string is no nesting, and what follows one still is.
        for string in [r#""\"{""#, r"'\'", "\"\"\"\n{\\\"\"\"{\"\"\"\"\"", "'''\n{'''''", r#""""#, "''"] {
            assert!(toml::from_str::<toml::Table>(&format!("a={string}")).is_ok(), "{string}");
            assert_eq!(nests(&format!("a={string}\nb.c.d=1")), 2, "{string}");
        }
    }

    #[test]
    fn a_broken_jar_is_not_one_over_a_limit() {
        let limits = Limits::default();
        assert!(limits.open(std::io::Cursor::new(b"no jar")).is_err_and(|e| e.starts_with("not a jar")));
        assert!(limits.check().is_ok());
    }
}
