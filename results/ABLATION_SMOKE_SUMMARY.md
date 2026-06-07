# Test Evidence Ablation Summary

Model: `qwen2.5-coder:1.5b`.

## Condition Means

| Condition | Behavior coverage | Path fidelity | Test-path accuracy | Unsupported rate | Missing-flow rate | Composite |
|---|---:|---:|---:|---:|---:|---:|
| full_tests | 0.1576 | 0.5903 | 1.0000 | 0.5000 | 0.7000 | 0.5175 |
| test_names_only | 0.2113 | 0.5347 | 0.0000 | 0.0000 | 0.8000 | 0.3498 |
| test_paths_only | 0.1799 | 0.1667 | 0.0000 | 0.1250 | 1.0000 | 0.2158 |
| test_snippets_only | 0.2113 | 0.5903 | 0.0000 | 0.0000 | 0.8000 | 0.3609 |
| without_tests | 0.3707 | 0.5347 | 0.0000 | 0.0000 | 0.6000 | 0.4296 |

## Paired Deltas Against `without_tests`

| Condition | Metric | Mean delta | Median delta | Positive | Negative | Zero |
|---|---|---:|---:|---:|---:|---:|
| full_tests | behavior_coverage | -0.2131 | -0.2131 | 0 | 2 | 0 |
| full_tests | path_fidelity | 0.0556 | 0.0556 | 1 | 0 | 1 |
| full_tests | test_path_mention_accuracy | 1.0000 | 1.0000 | 2 | 0 | 0 |
| full_tests | unsupported_behavior_rate | 0.5000 | 0.5000 | 1 | 0 | 1 |
| full_tests | missing_flow_step_rate | 0.1000 | 0.1000 | 1 | 0 | 1 |
| full_tests | composite_score | 0.0878 | 0.0878 | 1 | 1 | 0 |
| test_names_only | behavior_coverage | -0.1594 | -0.1594 | 0 | 2 | 0 |
| test_names_only | path_fidelity | 0.0000 | 0.0000 | 0 | 0 | 2 |
| test_names_only | test_path_mention_accuracy | 0.0000 | 0.0000 | 0 | 0 | 2 |
| test_names_only | unsupported_behavior_rate | 0.0000 | 0.0000 | 0 | 0 | 2 |
| test_names_only | missing_flow_step_rate | 0.2000 | 0.2000 | 1 | 0 | 1 |
| test_names_only | composite_score | -0.0798 | -0.0798 | 0 | 2 | 0 |
| test_paths_only | behavior_coverage | -0.1908 | -0.1908 | 0 | 2 | 0 |
| test_paths_only | path_fidelity | -0.3681 | -0.3681 | 0 | 2 | 0 |
| test_paths_only | test_path_mention_accuracy | 0.0000 | 0.0000 | 0 | 0 | 2 |
| test_paths_only | unsupported_behavior_rate | 0.1250 | 0.1250 | 1 | 0 | 1 |
| test_paths_only | missing_flow_step_rate | 0.4000 | 0.4000 | 1 | 0 | 1 |
| test_paths_only | composite_score | -0.2138 | -0.2138 | 0 | 2 | 0 |
| test_snippets_only | behavior_coverage | -0.1594 | -0.1594 | 0 | 2 | 0 |
| test_snippets_only | path_fidelity | 0.0556 | 0.0556 | 1 | 0 | 1 |
| test_snippets_only | test_path_mention_accuracy | 0.0000 | 0.0000 | 0 | 0 | 2 |
| test_snippets_only | unsupported_behavior_rate | 0.0000 | 0.0000 | 0 | 0 | 2 |
| test_snippets_only | missing_flow_step_rate | 0.2000 | 0.2000 | 1 | 0 | 1 |
| test_snippets_only | composite_score | -0.0687 | -0.0687 | 1 | 1 | 0 |
