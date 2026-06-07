# Test Evidence Ablation Summary

Model: `qwen2.5-coder:7b`.

## Condition Means

| Condition | Behavior coverage | Path fidelity | Test-path accuracy | Unsupported rate | Missing-flow rate | Composite |
|---|---:|---:|---:|---:|---:|---:|
| full_tests | 0.2512 | 0.4305 | 0.9058 | 0.1571 | 0.6569 | 0.5322 |
| test_names_only | 0.6650 | 0.5116 | 0.0095 | 0.0503 | 0.2777 | 0.5591 |
| test_paths_only | 0.9566 | 0.0153 | 0.9671 | 0.0000 | 0.0154 | 0.7826 |
| test_snippets_only | 0.3456 | 0.1808 | 0.5888 | 0.1910 | 0.5887 | 0.4527 |
| without_tests | 0.5473 | 0.5801 | 0.0139 | 0.0321 | 0.3562 | 0.5312 |

## Paired Deltas Against `without_tests`

| Condition | Metric | Mean delta | Median delta | Positive | Negative | Zero |
|---|---|---:|---:|---:|---:|---:|
| full_tests | behavior_coverage | -0.2962 | -0.1254 | 15 | 48 | 2 |
| full_tests | path_fidelity | -0.1496 | 0.0000 | 4 | 21 | 40 |
| full_tests | test_path_mention_accuracy | 0.8919 | 1.0000 | 64 | 0 | 1 |
| full_tests | unsupported_behavior_rate | 0.1251 | 0.0000 | 18 | 3 | 44 |
| full_tests | missing_flow_step_rate | 0.3008 | 0.2500 | 37 | 8 | 20 |
| full_tests | composite_score | 0.0010 | 0.0414 | 35 | 30 | 0 |
| test_names_only | behavior_coverage | 0.1177 | 0.0000 | 28 | 18 | 19 |
| test_names_only | path_fidelity | -0.0685 | 0.0000 | 5 | 13 | 47 |
| test_names_only | test_path_mention_accuracy | -0.0044 | 0.0000 | 0 | 1 | 64 |
| test_names_only | unsupported_behavior_rate | 0.0182 | 0.0000 | 7 | 5 | 53 |
| test_names_only | missing_flow_step_rate | -0.0785 | 0.0000 | 14 | 26 | 25 |
| test_names_only | composite_score | 0.0279 | 0.0000 | 29 | 20 | 16 |
| test_paths_only | behavior_coverage | 0.4093 | 0.5745 | 39 | 2 | 24 |
| test_paths_only | path_fidelity | -0.5648 | -0.5714 | 0 | 65 | 0 |
| test_paths_only | test_path_mention_accuracy | 0.9533 | 1.0000 | 65 | 0 | 0 |
| test_paths_only | unsupported_behavior_rate | -0.0321 | 0.0000 | 0 | 6 | 59 |
| test_paths_only | missing_flow_step_rate | -0.3408 | -0.2500 | 1 | 36 | 28 |
| test_paths_only | composite_score | 0.2514 | 0.3118 | 62 | 3 | 0 |
| test_snippets_only | behavior_coverage | -0.2017 | -0.0467 | 14 | 41 | 10 |
| test_snippets_only | path_fidelity | -0.3993 | -0.5000 | 3 | 47 | 15 |
| test_snippets_only | test_path_mention_accuracy | 0.5749 | 0.5000 | 57 | 0 | 8 |
| test_snippets_only | unsupported_behavior_rate | 0.1590 | 0.0000 | 17 | 2 | 46 |
| test_snippets_only | missing_flow_step_rate | 0.2326 | 0.2500 | 35 | 14 | 16 |
| test_snippets_only | composite_score | -0.0785 | -0.0400 | 29 | 35 | 1 |
