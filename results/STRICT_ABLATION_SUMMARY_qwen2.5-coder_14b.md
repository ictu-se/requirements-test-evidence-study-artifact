# Test Evidence Ablation Summary

Model: `qwen2.5-coder:14b`.

## Condition Means

| Condition | Behavior coverage | Path fidelity | Test-path accuracy | Unsupported rate | Missing-flow rate | Composite |
|---|---:|---:|---:|---:|---:|---:|
| full_tests | 0.1356 | 0.5027 | 0.7121 | 0.4215 | 0.8805 | 0.3786 |
| test_names_only | 0.1414 | 0.4608 | 0.0031 | 0.4285 | 0.8887 | 0.2229 |
| test_paths_only | 0.1591 | 0.4444 | 0.8044 | 0.3303 | 0.8349 | 0.4041 |
| test_snippets_only | 0.1336 | 0.5055 | 0.0706 | 0.3749 | 0.8744 | 0.2562 |
| without_tests | 0.1460 | 0.4827 | 0.0000 | 0.3565 | 0.8887 | 0.2358 |

## Paired Deltas Against `without_tests`

| Condition | Metric | Mean delta | Median delta | Positive | Negative | Zero |
|---|---|---:|---:|---:|---:|---:|
| full_tests | behavior_coverage | -0.0104 | -0.0077 | 26 | 35 | 4 |
| full_tests | path_fidelity | 0.0200 | 0.0000 | 15 | 12 | 38 |
| full_tests | test_path_mention_accuracy | 0.7121 | 1.0000 | 59 | 0 | 6 |
| full_tests | unsupported_behavior_rate | 0.0651 | 0.0000 | 24 | 16 | 25 |
| full_tests | missing_flow_step_rate | -0.0082 | 0.0000 | 11 | 12 | 42 |
| full_tests | composite_score | 0.1428 | 0.1509 | 55 | 8 | 2 |
| test_names_only | behavior_coverage | -0.0046 | 0.0000 | 27 | 29 | 9 |
| test_names_only | path_fidelity | -0.0220 | 0.0000 | 6 | 15 | 44 |
| test_names_only | test_path_mention_accuracy | 0.0031 | 0.0000 | 1 | 0 | 64 |
| test_names_only | unsupported_behavior_rate | 0.0721 | 0.0000 | 22 | 17 | 26 |
| test_names_only | missing_flow_step_rate | 0.0000 | 0.0000 | 7 | 7 | 51 |
| test_names_only | composite_score | -0.0129 | 0.0000 | 26 | 31 | 8 |
| test_paths_only | behavior_coverage | 0.0131 | 0.0066 | 37 | 19 | 9 |
| test_paths_only | path_fidelity | -0.0384 | 0.0000 | 5 | 18 | 42 |
| test_paths_only | test_path_mention_accuracy | 0.8044 | 1.0000 | 60 | 0 | 5 |
| test_paths_only | unsupported_behavior_rate | -0.0262 | 0.0000 | 12 | 21 | 32 |
| test_paths_only | missing_flow_step_rate | -0.0538 | 0.0000 | 6 | 16 | 43 |
| test_paths_only | composite_score | 0.1683 | 0.1914 | 59 | 5 | 1 |
| test_snippets_only | behavior_coverage | -0.0124 | -0.0057 | 26 | 37 | 2 |
| test_snippets_only | path_fidelity | 0.0227 | 0.0000 | 15 | 10 | 40 |
| test_snippets_only | test_path_mention_accuracy | 0.0706 | 0.0000 | 13 | 0 | 52 |
| test_snippets_only | unsupported_behavior_rate | 0.0185 | 0.0000 | 21 | 14 | 30 |
| test_snippets_only | missing_flow_step_rate | -0.0144 | 0.0000 | 11 | 13 | 41 |
| test_snippets_only | composite_score | 0.0204 | 0.0091 | 36 | 27 | 2 |
