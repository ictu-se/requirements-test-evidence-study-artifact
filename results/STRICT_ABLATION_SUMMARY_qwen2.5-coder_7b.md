# Test Evidence Ablation Summary

Model: `qwen2.5-coder:7b`.

## Condition Means

| Condition | Behavior coverage | Path fidelity | Test-path accuracy | Unsupported rate | Missing-flow rate | Composite |
|---|---:|---:|---:|---:|---:|---:|
| full_tests | 0.1082 | 0.3016 | 0.4982 | 0.4379 | 0.9210 | 0.2759 |
| test_names_only | 0.1342 | 0.3339 | 0.0000 | 0.3718 | 0.9618 | 0.1862 |
| test_paths_only | 0.1333 | 0.2823 | 0.6955 | 0.3372 | 0.9559 | 0.3201 |
| test_snippets_only | 0.1108 | 0.2387 | 0.2684 | 0.4254 | 0.9428 | 0.2134 |
| without_tests | 0.1387 | 0.3976 | 0.0000 | 0.3095 | 0.9574 | 0.2064 |

## Paired Deltas Against `without_tests`

| Condition | Metric | Mean delta | Median delta | Positive | Negative | Zero |
|---|---|---:|---:|---:|---:|---:|
| full_tests | behavior_coverage | -0.0306 | -0.0137 | 24 | 38 | 3 |
| full_tests | path_fidelity | -0.0960 | 0.0000 | 8 | 27 | 30 |
| full_tests | test_path_mention_accuracy | 0.4982 | 0.5000 | 55 | 0 | 10 |
| full_tests | unsupported_behavior_rate | 0.1285 | 0.0000 | 27 | 20 | 18 |
| full_tests | missing_flow_step_rate | -0.0364 | 0.0000 | 6 | 9 | 50 |
| full_tests | composite_score | 0.0695 | 0.0872 | 48 | 17 | 0 |
| test_names_only | behavior_coverage | -0.0045 | 0.0000 | 31 | 29 | 5 |
| test_names_only | path_fidelity | -0.0637 | 0.0000 | 5 | 21 | 39 |
| test_names_only | test_path_mention_accuracy | 0.0000 | 0.0000 | 0 | 0 | 65 |
| test_names_only | unsupported_behavior_rate | 0.0623 | 0.0000 | 27 | 16 | 22 |
| test_names_only | missing_flow_step_rate | 0.0044 | 0.0000 | 4 | 3 | 58 |
| test_names_only | composite_score | -0.0202 | -0.0098 | 23 | 37 | 5 |
| test_paths_only | behavior_coverage | -0.0055 | 0.0000 | 26 | 30 | 9 |
| test_paths_only | path_fidelity | -0.1153 | 0.0000 | 7 | 29 | 29 |
| test_paths_only | test_path_mention_accuracy | 0.6955 | 0.8000 | 63 | 0 | 2 |
| test_paths_only | unsupported_behavior_rate | 0.0277 | 0.0000 | 20 | 17 | 28 |
| test_paths_only | missing_flow_step_rate | -0.0015 | 0.0000 | 5 | 5 | 55 |
| test_paths_only | composite_score | 0.1138 | 0.0973 | 57 | 7 | 1 |
| test_snippets_only | behavior_coverage | -0.0280 | -0.0179 | 24 | 40 | 1 |
| test_snippets_only | path_fidelity | -0.1589 | -0.1667 | 5 | 35 | 25 |
| test_snippets_only | test_path_mention_accuracy | 0.2684 | 0.2000 | 38 | 0 | 27 |
| test_snippets_only | unsupported_behavior_rate | 0.1159 | 0.0000 | 26 | 22 | 17 |
| test_snippets_only | missing_flow_step_rate | -0.0146 | 0.0000 | 7 | 8 | 50 |
| test_snippets_only | composite_score | 0.0070 | 0.0382 | 38 | 26 | 1 |
