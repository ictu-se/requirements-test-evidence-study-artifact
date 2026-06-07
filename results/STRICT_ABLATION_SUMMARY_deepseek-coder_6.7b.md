# Test Evidence Ablation Summary

Model: `deepseek-coder:6.7b`.

## Condition Means

| Condition | Behavior coverage | Path fidelity | Test-path accuracy | Unsupported rate | Missing-flow rate | Composite |
|---|---:|---:|---:|---:|---:|---:|
| full_tests | 0.1098 | 0.4444 | 0.7910 | 0.4751 | 0.9764 | 0.3356 |
| test_names_only | 0.1159 | 0.4684 | 0.0359 | 0.4379 | 0.9656 | 0.1975 |
| test_paths_only | 0.1141 | 0.4736 | 0.7337 | 0.4385 | 0.9733 | 0.3361 |
| test_snippets_only | 0.1053 | 0.4854 | 0.6509 | 0.4641 | 0.9833 | 0.3143 |
| without_tests | 0.1101 | 0.5388 | 0.0518 | 0.4897 | 0.9910 | 0.2038 |

## Paired Deltas Against `without_tests`

| Condition | Metric | Mean delta | Median delta | Positive | Negative | Zero |
|---|---|---:|---:|---:|---:|---:|
| full_tests | behavior_coverage | -0.0002 | -0.0030 | 30 | 35 | 0 |
| full_tests | path_fidelity | -0.0943 | 0.0000 | 13 | 29 | 23 |
| full_tests | test_path_mention_accuracy | 0.7391 | 1.0000 | 60 | 1 | 4 |
| full_tests | unsupported_behavior_rate | -0.0146 | 0.0000 | 18 | 24 | 23 |
| full_tests | missing_flow_step_rate | -0.0146 | 0.0000 | 0 | 4 | 61 |
| full_tests | composite_score | 0.1318 | 0.1307 | 59 | 6 | 0 |
| test_names_only | behavior_coverage | 0.0059 | 0.0000 | 30 | 29 | 6 |
| test_names_only | path_fidelity | -0.0703 | 0.0000 | 8 | 24 | 33 |
| test_names_only | test_path_mention_accuracy | -0.0159 | 0.0000 | 1 | 3 | 61 |
| test_names_only | unsupported_behavior_rate | -0.0518 | 0.0000 | 19 | 23 | 23 |
| test_names_only | missing_flow_step_rate | -0.0254 | 0.0000 | 0 | 5 | 60 |
| test_names_only | composite_score | -0.0063 | 0.0000 | 30 | 30 | 5 |
| test_paths_only | behavior_coverage | 0.0040 | 0.0000 | 31 | 32 | 2 |
| test_paths_only | path_fidelity | -0.0651 | 0.0000 | 14 | 29 | 22 |
| test_paths_only | test_path_mention_accuracy | 0.6819 | 0.7500 | 57 | 1 | 7 |
| test_paths_only | unsupported_behavior_rate | -0.0513 | 0.0000 | 14 | 24 | 27 |
| test_paths_only | missing_flow_step_rate | -0.0177 | 0.0000 | 1 | 5 | 59 |
| test_paths_only | composite_score | 0.1323 | 0.1521 | 58 | 7 | 0 |
| test_snippets_only | behavior_coverage | -0.0048 | 0.0005 | 33 | 32 | 0 |
| test_snippets_only | path_fidelity | -0.0534 | 0.0000 | 13 | 23 | 29 |
| test_snippets_only | test_path_mention_accuracy | 0.5990 | 0.6667 | 56 | 3 | 6 |
| test_snippets_only | unsupported_behavior_rate | -0.0256 | 0.0000 | 14 | 24 | 27 |
| test_snippets_only | missing_flow_step_rate | -0.0077 | 0.0000 | 0 | 2 | 63 |
| test_snippets_only | composite_score | 0.1105 | 0.1256 | 54 | 11 | 0 |
