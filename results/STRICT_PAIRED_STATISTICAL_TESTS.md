# Strict Paired Statistical Summary

Deltas are computed against `without_tests` within the same use case. Confidence intervals are paired bootstrap 95% intervals over use cases. The sign-test p-value is a two-sided exact sign test over nonzero paired deltas.

| Model | Condition | Metric | Mean delta | 95% CI | Positive | Negative | Zero | Sign p |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `deepseek-coder:6.7b` | `full_tests` | behavior_coverage | -0.0002 | [-0.0156, 0.0148] | 30 | 35 | 0 | 0.6201 |
| `deepseek-coder:6.7b` | `full_tests` | test_path_mention_accuracy | 0.7391 | [0.6497, 0.8234] | 60 | 1 | 4 | 0.0000 |
| `deepseek-coder:6.7b` | `full_tests` | unsupported_behavior_rate | -0.0146 | [-0.1179, 0.0931] | 18 | 24 | 23 | 0.4408 |
| `deepseek-coder:6.7b` | `full_tests` | composite_score | 0.1318 | [0.1078, 0.1551] | 59 | 6 | 0 | 0.0000 |
| `deepseek-coder:6.7b` | `test_paths_only` | behavior_coverage | 0.0040 | [-0.0093, 0.0172] | 31 | 32 | 2 | 1.0000 |
| `deepseek-coder:6.7b` | `test_paths_only` | test_path_mention_accuracy | 0.6819 | [0.5936, 0.7671] | 57 | 1 | 7 | 0.0000 |
| `deepseek-coder:6.7b` | `test_paths_only` | unsupported_behavior_rate | -0.0513 | [-0.1603, 0.0603] | 14 | 24 | 27 | 0.1433 |
| `deepseek-coder:6.7b` | `test_paths_only` | composite_score | 0.1323 | [0.1074, 0.1568] | 58 | 7 | 0 | 0.0000 |
| `deepseek-coder:6.7b` | `test_snippets_only` | behavior_coverage | -0.0048 | [-0.0196, 0.0101] | 33 | 32 | 0 | 1.0000 |
| `deepseek-coder:6.7b` | `test_snippets_only` | test_path_mention_accuracy | 0.5990 | [0.4928, 0.6992] | 56 | 3 | 6 | 0.0000 |
| `deepseek-coder:6.7b` | `test_snippets_only` | unsupported_behavior_rate | -0.0256 | [-0.1397, 0.0974] | 14 | 24 | 27 | 0.1433 |
| `deepseek-coder:6.7b` | `test_snippets_only` | composite_score | 0.1105 | [0.0824, 0.1375] | 54 | 11 | 0 | 0.0000 |
| `qwen2.5-coder:14b` | `full_tests` | behavior_coverage | -0.0104 | [-0.0239, 0.0036] | 26 | 35 | 4 | 0.3057 |
| `qwen2.5-coder:14b` | `full_tests` | test_path_mention_accuracy | 0.7121 | [0.6259, 0.7932] | 59 | 0 | 6 | 0.0000 |
| `qwen2.5-coder:14b` | `full_tests` | unsupported_behavior_rate | 0.0651 | [-0.0305, 0.1628] | 24 | 16 | 25 | 0.2682 |
| `qwen2.5-coder:14b` | `full_tests` | composite_score | 0.1428 | [0.1165, 0.1693] | 55 | 8 | 2 | 0.0000 |
| `qwen2.5-coder:14b` | `test_paths_only` | behavior_coverage | 0.0131 | [0.0004, 0.0266] | 37 | 19 | 9 | 0.0222 |
| `qwen2.5-coder:14b` | `test_paths_only` | test_path_mention_accuracy | 0.8044 | [0.7278, 0.8787] | 60 | 0 | 5 | 0.0000 |
| `qwen2.5-coder:14b` | `test_paths_only` | unsupported_behavior_rate | -0.0262 | [-0.1010, 0.0526] | 12 | 21 | 32 | 0.1628 |
| `qwen2.5-coder:14b` | `test_paths_only` | composite_score | 0.1683 | [0.1417, 0.1932] | 59 | 5 | 1 | 0.0000 |
| `qwen2.5-coder:14b` | `test_snippets_only` | behavior_coverage | -0.0124 | [-0.0260, 0.0021] | 26 | 37 | 2 | 0.2074 |
| `qwen2.5-coder:14b` | `test_snippets_only` | test_path_mention_accuracy | 0.0706 | [0.0349, 0.1114] | 13 | 0 | 52 | 0.0002 |
| `qwen2.5-coder:14b` | `test_snippets_only` | unsupported_behavior_rate | 0.0185 | [-0.0817, 0.1146] | 21 | 14 | 30 | 0.3105 |
| `qwen2.5-coder:14b` | `test_snippets_only` | composite_score | 0.0204 | [-0.0010, 0.0417] | 36 | 27 | 2 | 0.3135 |
| `qwen2.5-coder:32b` | `full_tests` | behavior_coverage | -0.0109 | [-0.0264, 0.0053] | 25 | 39 | 1 | 0.1034 |
| `qwen2.5-coder:32b` | `full_tests` | test_path_mention_accuracy | 0.6306 | [0.5536, 0.7051] | 63 | 0 | 2 | 0.0000 |
| `qwen2.5-coder:32b` | `full_tests` | unsupported_behavior_rate | 0.0518 | [-0.0241, 0.1262] | 23 | 16 | 26 | 0.3368 |
| `qwen2.5-coder:32b` | `full_tests` | composite_score | 0.1249 | [0.1037, 0.1465] | 60 | 5 | 0 | 0.0000 |
| `qwen2.5-coder:32b` | `test_paths_only` | behavior_coverage | 0.0033 | [-0.0110, 0.0181] | 29 | 28 | 8 | 1.0000 |
| `qwen2.5-coder:32b` | `test_paths_only` | test_path_mention_accuracy | 0.6568 | [0.5730, 0.7374] | 60 | 0 | 5 | 0.0000 |
| `qwen2.5-coder:32b` | `test_paths_only` | unsupported_behavior_rate | 0.0025 | [-0.0695, 0.0768] | 17 | 22 | 26 | 0.5224 |
| `qwen2.5-coder:32b` | `test_paths_only` | composite_score | 0.1256 | [0.1023, 0.1479] | 61 | 4 | 0 | 0.0000 |
| `qwen2.5-coder:32b` | `test_snippets_only` | behavior_coverage | -0.0168 | [-0.0321, -0.0006] | 28 | 36 | 1 | 0.3817 |
| `qwen2.5-coder:32b` | `test_snippets_only` | test_path_mention_accuracy | 0.3910 | [0.3170, 0.4681] | 49 | 0 | 16 | 0.0000 |
| `qwen2.5-coder:32b` | `test_snippets_only` | unsupported_behavior_rate | 0.0803 | [-0.0047, 0.1657] | 26 | 19 | 20 | 0.3713 |
| `qwen2.5-coder:32b` | `test_snippets_only` | composite_score | 0.0601 | [0.0356, 0.0853] | 47 | 18 | 0 | 0.0004 |
| `qwen2.5-coder:7b` | `full_tests` | behavior_coverage | -0.0306 | [-0.0489, -0.0133] | 24 | 38 | 3 | 0.0980 |
| `qwen2.5-coder:7b` | `full_tests` | test_path_mention_accuracy | 0.4982 | [0.4193, 0.5789] | 55 | 0 | 10 | 0.0000 |
| `qwen2.5-coder:7b` | `full_tests` | unsupported_behavior_rate | 0.1285 | [0.0179, 0.2421] | 27 | 20 | 18 | 0.3817 |
| `qwen2.5-coder:7b` | `full_tests` | composite_score | 0.0695 | [0.0354, 0.1036] | 48 | 17 | 0 | 0.0002 |
| `qwen2.5-coder:7b` | `test_paths_only` | behavior_coverage | -0.0055 | [-0.0162, 0.0046] | 26 | 30 | 9 | 0.6889 |
| `qwen2.5-coder:7b` | `test_paths_only` | test_path_mention_accuracy | 0.6955 | [0.6169, 0.7730] | 63 | 0 | 2 | 0.0000 |
| `qwen2.5-coder:7b` | `test_paths_only` | unsupported_behavior_rate | 0.0277 | [-0.0421, 0.1013] | 20 | 17 | 28 | 0.7428 |
| `qwen2.5-coder:7b` | `test_paths_only` | composite_score | 0.1138 | [0.0906, 0.1374] | 57 | 7 | 1 | 0.0000 |
| `qwen2.5-coder:7b` | `test_snippets_only` | behavior_coverage | -0.0280 | [-0.0462, -0.0103] | 24 | 40 | 1 | 0.0599 |
| `qwen2.5-coder:7b` | `test_snippets_only` | test_path_mention_accuracy | 0.2684 | [0.1985, 0.3434] | 38 | 0 | 27 | 0.0000 |
| `qwen2.5-coder:7b` | `test_snippets_only` | unsupported_behavior_rate | 0.1159 | [0.0013, 0.2328] | 26 | 22 | 17 | 0.6655 |
| `qwen2.5-coder:7b` | `test_snippets_only` | composite_score | 0.0070 | [-0.0253, 0.0385] | 38 | 26 | 1 | 0.1686 |
