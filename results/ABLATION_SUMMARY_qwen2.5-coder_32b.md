# Test Evidence Ablation Summary

Model: `qwen2.5-coder:32b`.

## Condition Means

| Condition | Behavior coverage | Path fidelity | Test-path accuracy | Unsupported rate | Missing-flow rate | Composite |
|---|---:|---:|---:|---:|---:|---:|
| full_tests | 0.3061 | 0.6033 | 0.7975 | 0.2705 | 0.5808 | 0.5635 |
| test_names_only | 0.9712 | 0.6094 | 0.0139 | 0.0212 | 0.0308 | 0.7092 |
| test_paths_only | 1.0000 | 0.5354 | 0.9295 | 0.0000 | 0.0000 | 0.8930 |
| test_snippets_only | 0.5210 | 0.4064 | 0.4653 | 0.2358 | 0.4285 | 0.5453 |
| without_tests | 0.7401 | 0.6069 | 0.0139 | 0.0377 | 0.2046 | 0.6145 |

## Paired Deltas Against `without_tests`

| Condition | Metric | Mean delta | Median delta | Positive | Negative | Zero |
|---|---|---:|---:|---:|---:|---:|
| full_tests | behavior_coverage | -0.4341 | -0.6447 | 7 | 48 | 10 |
| full_tests | path_fidelity | -0.0036 | 0.0000 | 2 | 3 | 60 |
| full_tests | test_path_mention_accuracy | 0.7836 | 1.0000 | 59 | 0 | 6 |
| full_tests | unsupported_behavior_rate | 0.2328 | 0.0000 | 27 | 4 | 34 |
| full_tests | missing_flow_step_rate | 0.3762 | 0.5000 | 41 | 10 | 14 |
| full_tests | composite_score | -0.0510 | -0.0988 | 28 | 37 | 0 |
| test_names_only | behavior_coverage | 0.2311 | 0.0000 | 24 | 2 | 39 |
| test_names_only | path_fidelity | 0.0026 | 0.0000 | 1 | 1 | 63 |
| test_names_only | test_path_mention_accuracy | 0.0000 | 0.0000 | 0 | 0 | 65 |
| test_names_only | unsupported_behavior_rate | -0.0165 | 0.0000 | 2 | 6 | 57 |
| test_names_only | missing_flow_step_rate | -0.1738 | 0.0000 | 2 | 22 | 41 |
| test_names_only | composite_score | 0.0947 | 0.0000 | 25 | 3 | 37 |
| test_paths_only | behavior_coverage | 0.2599 | 0.0000 | 24 | 0 | 41 |
| test_paths_only | path_fidelity | -0.0714 | 0.0000 | 1 | 7 | 57 |
| test_paths_only | test_path_mention_accuracy | 0.9156 | 1.0000 | 65 | 0 | 0 |
| test_paths_only | unsupported_behavior_rate | -0.0377 | 0.0000 | 0 | 6 | 59 |
| test_paths_only | missing_flow_step_rate | -0.2046 | 0.0000 | 0 | 22 | 43 |
| test_paths_only | composite_score | 0.2785 | 0.2000 | 65 | 0 | 0 |
| test_snippets_only | behavior_coverage | -0.2191 | -0.1279 | 14 | 36 | 15 |
| test_snippets_only | path_fidelity | -0.2005 | 0.0000 | 0 | 21 | 44 |
| test_snippets_only | test_path_mention_accuracy | 0.4515 | 0.5000 | 49 | 0 | 16 |
| test_snippets_only | unsupported_behavior_rate | 0.1981 | 0.0000 | 24 | 4 | 37 |
| test_snippets_only | missing_flow_step_rate | 0.2238 | 0.0000 | 30 | 16 | 19 |
| test_snippets_only | composite_score | -0.0692 | 0.0000 | 27 | 31 | 7 |
