# LLM Judge Metric Audit Summary

This audit samples strict-run predictions and asks a local LLM judge to rate behavior alignment, flow coverage, unsupported behavior, and trace grounding against the gold annotation. It is not used as ground truth; it checks whether the lexical metrics point in the same broad direction as an independent semantic judge.

- Audit rows: 50
- Judge parse OK: 50/50
- Pearson correlation between lexical behavior coverage and judge behavior alignment: 0.4926
- Pearson correlation between test-path mention accuracy and judge trace grounding: 0.2630
- Pearson correlation between unsupported-behavior rate and judge unsupported behavior: 0.0964

## Condition Means

| Condition | n | Judge behavior | Judge flow | Judge unsupported | Judge trace | Metric behavior | Metric test-path |
|---|---:|---:|---:|---:|---:|---:|---:|
| `full_tests` | 10 | 1.5000 | 1.5000 | 0.9000 | 2.0000 | 0.1293 | 0.7250 |
| `test_names_only` | 10 | 1.1000 | 1.3000 | 0.7000 | 1.6000 | 0.1250 | 0.0000 |
| `test_paths_only` | 10 | 1.3000 | 1.7000 | 0.5000 | 2.0000 | 0.1426 | 0.9083 |
| `test_snippets_only` | 10 | 1.5000 | 1.7000 | 0.7000 | 1.8000 | 0.1302 | 0.0875 |
| `without_tests` | 10 | 1.6000 | 1.6000 | 0.7000 | 1.9000 | 0.1594 | 0.0000 |
