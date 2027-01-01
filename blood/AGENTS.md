# Hopper Blood development rules

- Use pinned Blood 0.0.29. Check `blood guide`, official signatures and real examples/tests before using a new API. Do not invent syntax.
- Preserve licenses and credit. Do not copy closed-license code or decompile JARs.
- Do not mechanically edit original generated mappings in `library/generated/`. Verify SDK availability against `core/data/hooks.txt`, its Sunrise counterpart, the chosen SDK and the game build. Unknown and missing are different statuses.
- Write new code comments, documentation and user-facing messages in English. Preserve SDK identifiers, CLI flags, JSON protocol fields, license text and original data.
- Native Blood functions and explicit Rust fallback must remain distinct. Partial support needs an explicit diagnostic; incomplete hooks must never be published as a finished .hmod.
- Do development work in a fork. The responsible contributor opens any pull request; target `experimental/blood`, not `main`, unless maintainers explicitly agree otherwise. Run `blood check`, `blood test`, `blood lint`, `blood build`, and real integration checks. Do not claim in-game parity without actually running the game.
