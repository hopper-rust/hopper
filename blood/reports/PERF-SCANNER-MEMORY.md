# Flat scanner index and sorted known-class vector

Use one sorted structural index retaining original mapping/alias order, move already parsed entries into reserved storage, binary-search known classes and IDs where sorted, and stream ordered unknown-member groups. Preserve duplicate ID, alias, ancestor and prefix behavior. No skipped TOML file validation, no persistent cache.

46/46 native checker tests; actual release 24/24 full report rows matched the pinned original Rust release. Five alternating pairs per group, two warmups, exact report parity, same authored local fixtures and warm page cache. Three successive quiet pilot windows: prior Blood compact parallel index, optimized Blood default, and optimized Blood with optional four-thread config (not the adopted production default). Rust medians differ between windows; no inter-window speed claim based on ratio alone.

| Raw/slim workload | Prior Blood wall / RSS | New default Blood wall / RSS | Paired Rust wall / RSS (new default) | New Rust/Blood | Config cap4 Blood wall / RSS |
|---|---:|---:|---:|---:|---:|
| published_archive/small_mixed | 53.6ms / 22.3MiB | 47.3ms / 17.9MiB | 57.7ms / 15.7MiB | 1.22x | 66.9ms / 17.8MiB |
| published_archive/mapping_coverage_52 | 263.0ms / 43.9MiB | 202.8ms / 39.2MiB | 655.0ms / 46.9MiB | 3.23x | 201.5ms / 37.9MiB |
| published_archive/distinct_classes_5000 | 86.6ms / 29.4MiB | 78.6ms / 24.7MiB | 106.4ms / 24.2MiB | 1.35x | 95.2ms / 24.6MiB |
| already_slimmed/small_mixed | 52.2ms / 22.2MiB | 43.6ms / 17.9MiB | 57.9ms / 16.3MiB | 1.33x | 47.5ms / 17.7MiB |
| already_slimmed/mapping_coverage_52 | 222.0ms / 43.8MiB | 192.4ms / 39.2MiB | 661.8ms / 46.8MiB | 3.44x | 195.6ms / 37.9MiB |
| already_slimmed/distinct_classes_5000 | 87.7ms / 29.4MiB | 86.3ms / 24.8MiB | 99.4ms / 23.7MiB | 1.15x | 91.1ms / 24.7MiB |

Lower peak RSS in all six candidate groups compared with the prior Blood control, and lower absolute wall medians in the observed successive windows. Heavy scanner exceeds 3x Rust and uses less RAM; small and distinct cases still need improvement. Four-thread cap probe did not justify changing the default. Pilot, not survey.
