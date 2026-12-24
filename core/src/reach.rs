//! Which of a mod's classes its own starting points lead to. Code for another mod that none of them
//! leads to (a JEI plugin, a config screen provider) is only used when that other mod is there.
//!
//! Only names are followed, so a class that is named but guarded (`isModLoaded`) counts as led to.

use crate::classfile::ClassInfo;
use crate::limits::Limits;
use std::collections::{BTreeMap, BTreeSet};

/// The entry points Fabric Loader and Mod Menu call. Others are another mod's: it calls them when it's there.
pub(crate) const ENTRY_POINTS: &[&str] = &["main", "client", "server", "preLaunch", "modmenu"];
/// Of the classes read, at least this share (in percent) has to be led to. With less, the mod starts in a
/// way Hopper doesn't see, or is itself a part for another mod, so nothing is called optional. In 700 real
/// mods, those made for another mod had up to 68. A few with real support on the side have less than this.
const ENOUGH: usize = 75;
/// The most links between classes kept. The most seen in 700 mods: 55,028. With more, nothing is called optional.
const MAX_LINKS: usize = 1_000_000;

/// The classes read and the names each uses. A name is kept once.
#[derive(Default)]
pub(crate) struct Links {
    ids: BTreeMap<String, u32>,
    links: Vec<(u32, u32)>,
    starts: BTreeSet<u32>,
    read: BTreeSet<u32>,
    /// Something couldn't be followed, so nothing is called optional.
    unsure: bool,
}

impl Links {
    fn id(&mut self, name: &str) -> u32 {
        if let Some(&id) = self.ids.get(name) {
            return id;
        }
        let id = self.ids.len() as u32;
        self.ids.insert(name.into(), id);
        id
    }

    /// Adds a class of the mod and `uses`, the names it uses that are the mod's or another mod's. The
    /// caller has counted those with [`Limits`].
    pub fn class(&mut self, name: &str, uses: &BTreeSet<&str>, start: bool) {
        if self.links.len() + uses.len() > MAX_LINKS {
            self.unsure = true;
            return;
        }
        let from = self.id(name);
        self.read.insert(from);
        if start {
            self.starts.insert(from);
        }
        for to in uses {
            let to = self.id(to);
            self.links.push((from, to));
        }
    }

    /// Nothing is called optional from here on.
    pub fn give_up(&mut self) {
        self.unsure = true;
    }

    /// Adds the classes a mod's metadata starts.
    pub fn start(&mut self, classes: Vec<String>) {
        for class in classes {
            let id = self.id(&class);
            self.starts.insert(id);
        }
    }

    /// Adds a `META-INF/services` file: whoever loads the service `name` leads to the classes listed.
    pub fn service(&mut self, name: &str, list: &str, own: &BTreeSet<String>, limits: &Limits) {
        // Only the mod's own service: another mod's is loaded by that mod.
        if !own.contains(name) {
            return;
        }
        let classes = list.lines().map(|l| l.split('#').next().unwrap_or_default().trim()).filter(|l| !l.is_empty());
        for class in classes {
            if self.links.len() >= MAX_LINKS || !(own.contains(class) || limits.report(class.len())) {
                self.unsure = true;
                return;
            }
            let link = (self.id(name), self.id(class));
            self.links.push(link);
        }
    }

    /// Whether the classes in `outside`, which aren't the mod's, are only used by classes that nothing the
    /// mod starts leads to.
    pub fn only_optional<'a>(&self, outside: impl Iterator<Item = &'a String>) -> bool {
        let mut next: BTreeMap<u32, Vec<u32>> = BTreeMap::new();
        for &(from, to) in &self.links {
            next.entry(from).or_default().push(to);
        }
        let mut led_to = BTreeSet::new();
        let mut todo: Vec<u32> = self.starts.iter().copied().collect();
        while let Some(class) = todo.pop() {
            if led_to.insert(class) {
                todo.extend(next.get(&class).into_iter().flatten().filter(|to| !led_to.contains(to)));
            }
        }
        let own = self.read.intersection(&led_to).count();
        let mut used = outside.filter_map(|c| self.ids.get(c)).peekable();
        !self.unsure && used.peek().is_some() && own * 100 >= self.read.len() * ENOUGH && used.all(|c| !led_to.contains(c))
    }
}

/// Whether Mixin itself starts this class: a mixin, or the plugin a mixin config names. Mixins into other
/// mods count too: a mod that patches one can be there only for that.
pub(crate) fn started_by_mixin(class: &ClassInfo) -> bool {
    let plugin = "org.spongepowered.asm.mixin.extensibility.IMixinConfigPlugin";
    class.mixin.is_some() || class.refs.iter().any(|r| r.class == plugin)
}
