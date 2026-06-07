# Test Evidence Ablation Summary

Model: `deepseek-coder:6.7b`.

## Condition Means

| Condition | Behavior coverage | Path fidelity | Test-path accuracy | Unsupported rate | Missing-flow rate | Composite |
|---|---:|---:|---:|---:|---:|---:|
| full_tests | 0.7549 | 0.5770 | 0.8264 | 0.0855 | 0.2018 | 0.7697 |
| test_names_only | 0.9869 | 0.6761 | 0.0249 | 0.0077 | 0.0154 | 0.7308 |
| test_paths_only | 0.9884 | 0.7371 | 0.7815 | 0.0000 | 0.0154 | 0.8969 |
| test_snippets_only | 0.9260 | 0.5798 | 0.6910 | 0.0397 | 0.0741 | 0.8161 |
| without_tests | 0.9881 | 0.6556 | 0.0139 | 0.0000 | 0.0154 | 0.7271 |

## Paired Deltas Against `without_tests`

| Condition | Metric | Mean delta | Median delta | Positive | Negative | Zero |
|---|---|---:|---:|---:|---:|---:|
| full_tests | behavior_coverage | -0.2332 | 0.0000 | 1 | 19 | 45 |
| full_tests | path_fidelity | -0.0786 | 0.0000 | 2 | 16 | 47 |
| full_tests | test_path_mention_accuracy | 0.8125 | 1.0000 | 55 | 0 | 10 |
| full_tests | unsupported_behavior_rate | 0.0855 | 0.0000 | 8 | 0 | 57 |
| full_tests | missing_flow_step_rate | 0.1864 | 0.0000 | 18 | 1 | 46 |
| full_tests | composite_score | 0.0426 | 0.1714 | 42 | 19 | 4 |
| test_names_only | behavior_coverage | -0.0013 | 0.0000 | 0 | 1 | 64 |
| test_names_only | path_fidelity | 0.0205 | 0.0000 | 7 | 2 | 56 |
| test_names_only | test_path_mention_accuracy | 0.0110 | 0.0000 | 1 | 1 | 63 |
| test_names_only | unsupported_behavior_rate | 0.0077 | 0.0000 | 1 | 0 | 64 |
| test_names_only | missing_flow_step_rate | 0.0000 | 0.0000 | 0 | 0 | 65 |
| test_names_only | composite_score | 0.0037 | 0.0000 | 7 | 4 | 54 |
| test_paths_only | behavior_coverage | 0.0002 | 0.0000 | 1 | 0 | 64 |
| test_paths_only | path_fidelity | 0.0815 | 0.0000 | 20 | 0 | 45 |
| test_paths_only | test_path_mention_accuracy | 0.7676 | 1.0000 | 51 | 0 | 14 |
| test_paths_only | unsupported_behavior_rate | 0.0000 | 0.0000 | 0 | 0 | 65 |
| test_paths_only | missing_flow_step_rate | 0.0000 | 0.0000 | 0 | 0 | 65 |
| test_paths_only | composite_score | 0.1699 | 0.2000 | 58 | 0 | 7 |
| test_snippets_only | behavior_coverage | -0.0622 | 0.0000 | 1 | 5 | 59 |
| test_snippets_only | path_fidelity | -0.0757 | 0.0000 | 1 | 20 | 44 |
| test_snippets_only | test_path_mention_accuracy | 0.6772 | 0.7500 | 53 | 0 | 12 |
| test_snippets_only | unsupported_behavior_rate | 0.0397 | 0.0000 | 4 | 0 | 61 |
| test_snippets_only | missing_flow_step_rate | 0.0587 | 0.0000 | 5 | 1 | 59 |
| test_snippets_only | composite_score | 0.0890 | 0.1200 | 49 | 6 | 10 |
