# Strict Best Condition Summary

| Model | Best composite condition | Composite | Best test-path accuracy condition | Test-path accuracy | Lowest unsupported condition | Unsupported rate |
|---|---|---:|---|---:|---|---:|
| `deepseek-coder:6.7b` | `test_paths_only` | 0.3361 | `full_tests` | 0.7910 | `test_names_only` | 0.4379 |
| `qwen2.5-coder:7b` | `test_paths_only` | 0.3201 | `test_paths_only` | 0.6955 | `without_tests` | 0.3095 |
| `qwen2.5-coder:14b` | `test_paths_only` | 0.4041 | `test_paths_only` | 0.8044 | `test_paths_only` | 0.3303 |
| `qwen2.5-coder:32b` | `test_paths_only` | 0.3640 | `test_paths_only` | 0.6568 | `without_tests` | 0.3199 |

Main reading: `test_paths_only` is the most reliable condition for strict requirements recovery. Full test snippets improve grounding in some cases but do not reliably improve behavior recovery and often increase unsupported behavior.
