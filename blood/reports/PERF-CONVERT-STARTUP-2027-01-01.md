# Conversion startup optimization

Use an exact event-map lookup proof to avoid duplicate pure conversion only when no custom hook mapping was used. Maintain exact behavior when custom mappings or mapping limit can affect output. The folder conversion projection reads and validates every library TOML entry, preserving discovery-order errors, but avoids retaining unused full mapping indexes. Bounded parallel parsing reduces elapsed time without dropping validation.

Compiler check passed, four focused native tests, 293/293 before/after real CLI exit/stdout/stderr byte-identical (187 original captures, JSON/text rich cases, empty and malformed/custom library guards).

## Actual release pilot

Five alternating exact-output paired samples; milliseconds p50. Rust baseline pinned 1b56e8e4c828aed9278654a4b96b7e7e9021c1de. No virtual machine or mock work.

| Workload | Rust | Blood optimized | Rust/Blood |
| --- | ---: | ---: | ---: |
| Empty folder | 42.43 | 19.48 | 2.18x |
| Action bar | 57.73 | 23.44 | 2.46x |
| Nested Point | 45.76 | 20.27 | 2.26x |
| HUD | 54.70 | 22.63 | 2.42x |
| 256 statements | 73.41 | 24.75 | 2.97x |
| 48-file batch | 67.70 | 25.30 | 2.68x |
| 32-file mixed batch | 108.03 | 32.98 | 3.28x |

The five-pair pilot exceeds 2x on these matched inputs. Confirm with larger paired samples on the integrated release; no workload-independent speed claim. No source validation or security guard removed.
