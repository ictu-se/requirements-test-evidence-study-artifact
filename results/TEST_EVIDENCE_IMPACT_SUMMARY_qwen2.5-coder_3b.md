# Test Evidence Impact Summary

Model: `qwen2.5-coder:3b`.

- Output rows: 130
- Paired use cases: 65
- Parse OK without tests: 62/65
- Parse OK with tests: 61/65

## Condition Means

| Condition | Behavior coverage | Path fidelity | Test-path mention accuracy | Unsupported behavior rate | Missing flow-step rate | Composite |
|---|---:|---:|---:|---:|---:|---:|
| without_tests | 0.3573 | 0.5627 | 0.0108 | 0.0762 | 0.3446 | 0.4729 |
| with_tests | 0.3554 | 0.5566 | 0.9277 | 0.1310 | 0.3308 | 0.6511 |

## Paired Deltas

Positive means the `with_tests` condition is larger than `without_tests`.

| Metric | Mean delta | Median delta | Positive | Negative | Zero |
|---|---:|---:|---:|---:|---:|
| delta_behavior_coverage | -0.0018 | 0.0000 | 27 | 27 | 11 |
| delta_path_fidelity | -0.0061 | 0.0000 | 2 | 2 | 61 |
| delta_test_path_mention_accuracy | 0.9169 | 1.0000 | 61 | 0 | 4 |
| delta_unsupported_behavior_rate | 0.0549 | 0.0000 | 10 | 6 | 49 |
| delta_missing_flow_step_rate | -0.0138 | 0.0000 | 15 | 13 | 37 |
| delta_composite_score | 0.1782 | 0.1959 | 57 | 6 | 2 |

## Initial Interpretation

Adding test evidence strongly improves whether the model mentions the relevant test paths. The paired composite score also improves for most use cases. However, the same evidence does not uniformly improve behavioral recovery: mean behavior coverage decreases by 0.0018, mean missing flow-step rate decreases by 0.0138, and mean unsupported behavior rate increases by 0.0549. The first empirical claim should therefore be framed as an evidence-routing effect rather than a universal quality gain.
