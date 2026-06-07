# Test Evidence Ablation Summary

Model: `qwen2.5-coder:1.5b`.

## Condition Means

| Condition | Behavior coverage | Path fidelity | Test-path accuracy | Unsupported rate | Missing-flow rate | Composite |
|---|---:|---:|---:|---:|---:|---:|
| full_tests | 0.0767 | 0.4236 | 1.0000 | 0.5000 | 1.0000 | 0.3539 |
| test_names_only | 0.1099 | 0.3611 | 0.0000 | 0.5000 | 1.0000 | 0.1497 |
| test_paths_only | 0.1214 | 0.3056 | 0.5833 | 0.8333 | 1.0000 | 0.2248 |
| test_snippets_only | 0.1079 | 0.4236 | 0.0000 | 0.5000 | 1.0000 | 0.1617 |
| without_tests | 0.1298 | 0.4792 | 0.0000 | 0.6667 | 1.0000 | 0.1616 |

## Paired Deltas Against `without_tests`

| Condition | Metric | Mean delta | Median delta | Positive | Negative | Zero |
|---|---|---:|---:|---:|---:|---:|
| full_tests | behavior_coverage | -0.0531 | -0.0531 | 0 | 2 | 0 |
| full_tests | path_fidelity | -0.0556 | -0.0556 | 0 | 1 | 1 |
| full_tests | test_path_mention_accuracy | 1.0000 | 1.0000 | 2 | 0 | 0 |
| full_tests | unsupported_behavior_rate | -0.1667 | -0.1667 | 0 | 1 | 1 |
| full_tests | missing_flow_step_rate | 0.0000 | 0.0000 | 0 | 0 | 2 |
| full_tests | composite_score | 0.1923 | 0.1923 | 2 | 0 | 0 |
| test_names_only | behavior_coverage | -0.0199 | -0.0199 | 0 | 1 | 1 |
| test_names_only | path_fidelity | -0.1181 | -0.1181 | 0 | 2 | 0 |
| test_names_only | test_path_mention_accuracy | 0.0000 | 0.0000 | 0 | 0 | 2 |
| test_names_only | unsupported_behavior_rate | -0.1667 | -0.1667 | 0 | 1 | 1 |
| test_names_only | missing_flow_step_rate | 0.0000 | 0.0000 | 0 | 0 | 2 |
| test_names_only | composite_score | -0.0119 | -0.0119 | 1 | 1 | 0 |
| test_paths_only | behavior_coverage | -0.0084 | -0.0084 | 1 | 1 | 0 |
| test_paths_only | path_fidelity | -0.1736 | -0.1736 | 0 | 2 | 0 |
| test_paths_only | test_path_mention_accuracy | 0.5833 | 0.5833 | 2 | 0 | 0 |
| test_paths_only | unsupported_behavior_rate | 0.1667 | 0.1667 | 1 | 0 | 1 |
| test_paths_only | missing_flow_step_rate | 0.0000 | 0.0000 | 0 | 0 | 2 |
| test_paths_only | composite_score | 0.0632 | 0.0632 | 2 | 0 | 0 |
| test_snippets_only | behavior_coverage | -0.0219 | -0.0219 | 0 | 1 | 1 |
| test_snippets_only | path_fidelity | -0.0556 | -0.0556 | 0 | 1 | 1 |
| test_snippets_only | test_path_mention_accuracy | 0.0000 | 0.0000 | 0 | 0 | 2 |
| test_snippets_only | unsupported_behavior_rate | -0.1667 | -0.1667 | 0 | 1 | 1 |
| test_snippets_only | missing_flow_step_rate | 0.0000 | 0.0000 | 0 | 0 | 2 |
| test_snippets_only | composite_score | 0.0001 | 0.0001 | 1 | 0 | 1 |
