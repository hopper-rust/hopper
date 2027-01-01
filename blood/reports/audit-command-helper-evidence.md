# Current command helper and omitted sibling functionality

Based on actual dynamic upstream fixture captures c004/c005/c006 and c160 against audit-merge-stage2. This is a bounded real functional improvement, not a raw declaration count.

The converter now recognizes a whole terminal same-class command helper call or explicit return-call. It forwards exactly the outer command context unchanged. The helper must be a unique same-name int-return method, with a proven generic Brigadier CommandContext<FabricClientCommandSource> and matching imported Fabric command callback version, correct nonshadowed direct builder/argument API, and private/static/final method or final owner (no dynamic override). Instance methods require instance call context. Exactly supported direct command action grammar and explicit successful terminal return are mandatory; helper recursion, unknown code, overloaded methods, alternate receivers, context computations, raw erased CommandContext, unresolved imports, nonvirtual dispatch uncertainty and synchronization remain inert. Imported Minecraft Component or Text and Brigadier getter classes are checked before emitting helper body lines. No arbitrary Java calls or hidden host API are inferred.

The actual raw original c004/c005 snippets omit imports and have erased CommandContext, so they remain explicitly refused. Their corrected valid counterparts add exact imports and nonvirtual generic method declarations; actual current Rust CLI and Blood converter projection match on both (4/4 converted, exact original comment/block/action and registration lines). Unknown open(context), even with valid types/imports, remains inert. A typed integer-getter helper and static/final-owned routes also passed native focused tests.

For quoted-path omission, original directional exposure closure now happens before conservative unresolved pair conflicts and again afterward. This prevents an already-omitted fallback from suppressing a distinct literal sibling. Actual c160 original 9/17 and new Blood 9/17 (both raw and explicit Component-import counterpart). The only active command usages remain pick help, group right <message:word>, and word <message:word>, in stable original order. Quoted branches, same-root fallback, and unsupported ambiguous deeper branches remain TODO.

Actual compiled proofs:
- Blood package check PASS; helper native 3/3 grouped tests (including multiple guards), sibling native 1/1, command native filter 17/17.
- Actual Blood converter wrapper release build PASS.
- Actual original Rust CLI, valid c004/c005 projections exactly equal; actual new Blood native raw refusal and c160 measured as above.
- Pinned rustc compiled and executed actual emitted Rust with recording host double: 14 input commands all expected results, and two actual generated Sunrise closure bodies compiled/executed with Hi and Some(1). Not an actual Java Brigadier library runtime or Minecraft gameplay test.

See audit-command-helper-check.txt, audit-command-helper-tests.txt, audit-command-helper-sibling-tests.txt, audit-command-helper-command-regression.txt, audit-command-helper-build.txt, audit-command-helper-proof.json and reproduction driver converter/audit_command_helper_proof.py.
