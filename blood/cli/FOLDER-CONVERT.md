# Native recursive Java folder analysis

```sh
hopper convert-native /path/to/java/project --json --library /path/to/hopper/library
hopper convert-native /path/to/java/project
HOPPER_BLOOD_NATIVE_CONVERT=native hopper convert /path/to/java/project --json
```

The native command enumerates lowercase `.java` files recursively, sorts their relative forward-slash paths, loads the actual local Hopper mapping catalog (including aliases), calls Blood's converter in-process and produces the original CLI's six JSON fields or text report. There is no Rust converter subprocess on this native route. It is the default for the original `convert` command on the verified Linux build. Inherited original `convert` options and projection use the historical Horizon report; target-specific complete packaging is a separate guarded route.

This is a developer analysis command, not a claim that every Java statement is translated or a mod is ready. Supported and retained code is returned, converter warnings and the explicit analysis boundary go to stderr, and the ordinary `hopper convert` uses the native path unless `HOPPER_BLOOD_NATIVE_CONVERT=rust` explicitly selects the original backend. Native mode never retries Rust after processing.

Unlike the original unrestricted folder recursion, the native path rejects symlinks/nonregular entries, invalid UTF-8, source files above 1 MiB, more than 4,096 Java files, over 16 MiB aggregate Java text, more than 32,768 directory entries and nesting above 128. Nothing is written, downloaded, executed, or compiled from the supplied Java files.

`proof/folder_convert.py --blood /path/to/hopper-blood --rust /path/to/original-hopper --out results.json` compares the actual native and unchanged Rust CLI executables. On the pinned corpus, 22/26 cases have exact JSON bytes and exact human output. Four have recorded converter semantic differences, not serialization discrepancies. All eight refusal/dispatch guards passed. Individual fixtures and differences are in [folder-convert-results.json](proof/folder-convert-results.json).

The offline [argv and error contract](proof/argv-contract-results.json) now compares 16 actual original/native CLI cases exactly (excluding the native analysis notice) including option positions, last positional values, missing arguments, missing source/library directories and ordinary files used as directories. It separately verifies the explicit original Rust backend and source symlink refusal. A normal regular file at the source root now produces the original OS 20 error; a missing or regular-file library root reports the original OS 2/20 error instead of a duplicate path. Other I/O and symlink safety policies are unchanged.
