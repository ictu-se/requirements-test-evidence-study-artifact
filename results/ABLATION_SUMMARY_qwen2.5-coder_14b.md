# Test Evidence Ablation Summary

Model: `qwen2.5-coder:14b`.

## Condition Means

| Condition | Behavior coverage | Path fidelity | Test-path accuracy | Unsupported rate | Missing-flow rate | Composite |
|---|---:|---:|---:|---:|---:|---:|
| full_tests | 0.4541 | 0.6585 | 0.8732 | 0.1524 | 0.4262 | 0.6694 |
| test_names_only | 1.0000 | 0.7571 | 0.0139 | 0.0000 | 0.0000 | 0.7542 |
| test_paths_only | 1.0000 | 0.0000 | 0.9885 | 0.0000 | 0.0000 | 0.7977 |
| test_snippets_only | 0.9250 | 0.5973 | 0.3873 | 0.0215 | 0.0500 | 0.7660 |
| without_tests | 1.0000 | 0.6872 | 0.0139 | 0.0000 | 0.0000 | 0.7402 |

## Paired Deltas Against `without_tests`

| Condition | Metric | Mean delta | Median delta | Positive | Negative | Zero |
|---|---|---:|---:|---:|---:|---:|
| full_tests | behavior_coverage | -0.5459 | -0.7419 | 0 | 44 | 21 |
| full_tests | path_fidelity | -0.0287 | 0.0000 | 5 | 8 | 52 |
| full_tests | test_path_mention_accuracy | 0.8593 | 1.0000 | 59 | 0 | 6 |
| full_tests | unsupported_behavior_rate | 0.1524 | 0.0000 | 17 | 0 | 48 |
| full_tests | missing_flow_step_rate | 0.4262 | 0.5000 | 42 | 0 | 23 |
| full_tests | composite_score | -0.0708 | -0.1197 | 22 | 41 | 2 |
| test_names_only | behavior_coverage | 0.0000 | 0.0000 | 0 | 0 | 65 |
| test_names_only | path_fidelity | 0.0699 | 0.0000 | 13 | 2 | 50 |
| test_names_only | test_path_mention_accuracy | 0.0000 | 0.0000 | 0 | 0 | 65 |
| test_names_only | unsupported_behavior_rate | 0.0000 | 0.0000 | 0 | 0 | 65 |
| test_names_only | missing_flow_step_rate | 0.0000 | 0.0000 | 0 | 0 | 65 |
| test_names_only | composite_score | 0.0140 | 0.0000 | 13 | 2 | 50 |
| test_paths_only | behavior_coverage | 0.0000 | 0.0000 | 0 | 0 | 65 |
| test_paths_only | path_fidelity | -0.6872 | -0.6667 | 0 | 65 | 0 |
| test_paths_only | test_path_mention_accuracy | 0.9746 | 1.0000 | 65 | 0 | 0 |
| test_paths_only | unsupported_behavior_rate | 0.0000 | 0.0000 | 0 | 0 | 65 |
| test_paths_only | missing_flow_step_rate | 0.0000 | 0.0000 | 0 | 0 | 65 |
| test_paths_only | composite_score | 0.0575 | 0.0667 | 53 | 1 | 11 |
| test_snippets_only | behavior_coverage | -0.0750 | 0.0000 | 0 | 6 | 59 |
| test_snippets_only | path_fidelity | -0.0899 | 0.0000 | 0 | 13 | 52 |
| test_snippets_only | test_path_mention_accuracy | 0.3735 | 0.0000 | 29 | 0 | 36 |
| test_snippets_only | unsupported_behavior_rate | 0.0215 | 0.0000 | 2 | 0 | 63 |
| test_snippets_only | missing_flow_step_rate | 0.0500 | 0.0000 | 5 | 0 | 60 |
| test_snippets_only | composite_score | 0.0258 | 0.0000 | 28 | 10 | 27 |
