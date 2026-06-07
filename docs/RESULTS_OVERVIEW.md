# Results Overview

This artifact evaluates how different representations of test evidence affect LLM-assisted recovery of user-visible behavior.

## Dataset Snapshot

- 184 annotated use cases were screened.
- 65 use cases had non-empty test evidence and were eligible for the test-evidence experiments.
- The eligible subset covers 10 repositories and 230 resolved test paths.

## Experiments

### Paired With/Without Test Evidence

Two local code models were evaluated under paired prompts with and without test evidence:

- `qwen2.5-coder:1.5b`
- `qwen2.5-coder:3b`

The archived raw outputs are in `results/with_without_test_outputs_*.jsonl`.

### Strict Evidence-Representation Ablation

Four larger local code models were evaluated under five evidence conditions:

- `without_tests`
- `test_names_only`
- `test_paths_only`
- `test_snippets_only`
- `full_tests`

The strict run withheld actor, use-case name, description, and main-flow hints. The archived raw outputs are in `results/strict_ablation_outputs_*.jsonl`.

### Repository Heterogeneity

Repository-level deltas compare `test_paths_only` against `without_tests` across the four larger models. The aggregate files are:

- `results/strict_repository_heterogeneity_by_model.csv`
- `results/strict_repository_heterogeneity_cross_model.csv`
- `results/STRICT_REPOSITORY_HETEROGENEITY.md`

### LLM Judge Audit

A stratified audit used a local judge model to compare selected metric dimensions against model-judged behavior alignment, trace grounding, and unsupported behavior. The audit files are:

- `results/llm_judge_metric_audit_qwen2.5-coder_14b_by_qwen2.5-coder_7b.csv`
- `results/llm_judge_audit_condition_summary_qwen2.5-coder_14b.csv`
- `results/LLM_JUDGE_METRIC_AUDIT_SUMMARY_qwen2.5-coder_14b.md`

## Reproduction Entry Point

Run:

```bash
python3 scripts/reproduce_analysis.py
```

The script rebuilds analysis outputs under `reproduced_results/` from archived prompt packs and raw model outputs.
