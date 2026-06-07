# Test Evidence Impact Summary

Model: `qwen2.5-coder:1.5b`.

- Output rows: 130
- Paired use cases: 65
- Parse OK without tests: 64/65
- Parse OK with tests: 63/65

## Condition Means

| Condition | Behavior coverage | Path fidelity | Test-path mention accuracy | Unsupported behavior rate | Missing flow-step rate | Composite |
|---|---:|---:|---:|---:|---:|---:|
| without_tests | 0.3037 | 0.4955 | 0.0139 | 0.1110 | 0.4951 | 0.4146 |
| with_tests | 0.2799 | 0.5370 | 0.8756 | 0.1434 | 0.5951 | 0.5660 |

## Paired Deltas

Positive means the `with_tests` condition is larger than `without_tests`.

| Metric | Mean delta | Median delta | Positive | Negative | Zero |
|---|---:|---:|---:|---:|---:|
| delta_behavior_coverage | -0.0238 | -0.0110 | 25 | 36 | 4 |
| delta_path_fidelity | 0.0415 | 0.0000 | 16 | 13 | 36 |
| delta_test_path_mention_accuracy | 0.8617 | 1.0000 | 59 | 0 | 6 |
| delta_unsupported_behavior_rate | 0.0323 | 0.0000 | 13 | 9 | 43 |
| delta_missing_flow_step_rate | 0.1000 | 0.0000 | 25 | 17 | 23 |
| delta_composite_score | 0.1514 | 0.1761 | 51 | 14 | 0 |

## Initial Interpretation

Adding test evidence strongly improves whether the model mentions the relevant test paths. The paired composite score also improves for most use cases. However, the same evidence does not uniformly improve behavioral recovery: mean behavior coverage decreases by 0.0238, mean missing flow-step rate increases by 0.1000, and mean unsupported behavior rate increases by 0.0323. The first empirical claim should therefore be framed as an evidence-routing effect rather than a universal quality gain.
