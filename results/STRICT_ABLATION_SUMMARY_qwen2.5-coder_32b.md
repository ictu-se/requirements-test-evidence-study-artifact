# Test Evidence Ablation Summary

Model: `qwen2.5-coder:32b`.

## Condition Means

| Condition | Behavior coverage | Path fidelity | Test-path accuracy | Unsupported rate | Missing-flow rate | Composite |
|---|---:|---:|---:|---:|---:|---:|
| full_tests | 0.1392 | 0.5061 | 0.6306 | 0.3717 | 0.9277 | 0.3633 |
| test_names_only | 0.1442 | 0.5042 | 0.0000 | 0.3656 | 0.9546 | 0.2286 |
| test_paths_only | 0.1534 | 0.4942 | 0.6568 | 0.3224 | 0.9423 | 0.3640 |
| test_snippets_only | 0.1334 | 0.4526 | 0.3910 | 0.4003 | 0.9408 | 0.2985 |
| without_tests | 0.1502 | 0.5066 | 0.0000 | 0.3199 | 0.9310 | 0.2384 |

## Paired Deltas Against `without_tests`

| Condition | Metric | Mean delta | Median delta | Positive | Negative | Zero |
|---|---|---:|---:|---:|---:|---:|
| full_tests | behavior_coverage | -0.0109 | -0.0167 | 25 | 39 | 1 |
| full_tests | path_fidelity | -0.0006 | 0.0000 | 10 | 8 | 47 |
| full_tests | test_path_mention_accuracy | 0.6306 | 0.5000 | 63 | 0 | 2 |
| full_tests | unsupported_behavior_rate | 0.0518 | 0.0000 | 23 | 16 | 26 |
| full_tests | missing_flow_step_rate | -0.0033 | 0.0000 | 12 | 14 | 39 |
| full_tests | composite_score | 0.1249 | 0.1212 | 60 | 5 | 0 |
| test_names_only | behavior_coverage | -0.0060 | 0.0000 | 32 | 27 | 6 |
| test_names_only | path_fidelity | -0.0024 | 0.0000 | 4 | 7 | 54 |
| test_names_only | test_path_mention_accuracy | 0.0000 | 0.0000 | 0 | 0 | 65 |
| test_names_only | unsupported_behavior_rate | 0.0456 | 0.0000 | 22 | 18 | 25 |
| test_names_only | missing_flow_step_rate | 0.0236 | 0.0000 | 11 | 5 | 49 |
| test_names_only | composite_score | -0.0097 | -0.0016 | 27 | 33 | 5 |
| test_paths_only | behavior_coverage | 0.0033 | 0.0000 | 29 | 28 | 8 |
| test_paths_only | path_fidelity | -0.0125 | 0.0000 | 8 | 10 | 47 |
| test_paths_only | test_path_mention_accuracy | 0.6568 | 0.6667 | 60 | 0 | 5 |
| test_paths_only | unsupported_behavior_rate | 0.0025 | 0.0000 | 17 | 22 | 26 |
| test_paths_only | missing_flow_step_rate | 0.0113 | 0.0000 | 8 | 6 | 51 |
| test_paths_only | composite_score | 0.1256 | 0.1191 | 61 | 4 | 0 |
| test_snippets_only | behavior_coverage | -0.0168 | -0.0192 | 28 | 36 | 1 |
| test_snippets_only | path_fidelity | -0.0540 | 0.0000 | 5 | 18 | 42 |
| test_snippets_only | test_path_mention_accuracy | 0.3910 | 0.3333 | 49 | 0 | 16 |
| test_snippets_only | unsupported_behavior_rate | 0.0803 | 0.0000 | 26 | 19 | 20 |
| test_snippets_only | missing_flow_step_rate | 0.0097 | 0.0000 | 12 | 10 | 43 |
| test_snippets_only | composite_score | 0.0601 | 0.0426 | 47 | 18 | 0 |
