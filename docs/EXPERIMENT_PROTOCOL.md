# Requirements-to-Test Evidence Study Protocol

## Aim

This study tests whether test evidence improves LLM recovery of user-visible use cases from software artifacts. The comparison is paired: each use case is evaluated once without test evidence and once with test paths and test snippets added to the prompt.

## Data Source

- Annotation file: `datasets/11_from_source_code_to_user_goals__annotations/use_case_ground_truth_v1.csv`
- Candidate repositories: `datasets/11_from_source_code_to_user_goals__candidate_repos/`
- Eligible rows: user-goal use cases with non-empty `test_paths`

The current inventory contains 65 eligible use cases from 10 repositories. All 230 annotated test paths resolve to files in the local candidate repositories.

## Conditions

- `without_tests`: prompt includes the use-case hints, code paths, and API paths, but no test paths or test snippets.
- `with_tests`: same prompt plus annotated test paths and clipped snippets from the corresponding test files.

The task prompt asks for strict JSON with:

- `actor`
- `use_case_name`
- `description`
- `main_flow`
- `behavior_claims`
- `evidence_paths`
- `test_path_mentions`
- `unsupported_behavior_warnings`

## Primary Metrics

- Behavior coverage: lexical overlap between predicted behavior claims and the annotated description/main flow.
- Path fidelity: fraction of annotated code/API paths mentioned in predicted evidence paths.
- Test-path mention accuracy: fraction of annotated test paths mentioned in predicted evidence/test-path fields.
- Unsupported behavior rate: fraction of predicted behavior claims with low overlap against the annotated behavior.
- Missing flow-step rate: fraction of annotated flow steps not matched by predicted behavior claims.
- Composite score: weighted summary used only for ranking and paired deltas.

## Planned Analyses

1. Inventory analysis: repository distribution, test-path density, test-name density, and snippet availability.
2. Paired impact analysis: `with_tests - without_tests` deltas for each metric.
3. Repository-level heterogeneity: identify where test evidence helps or hurts.
4. Qualitative error analysis: cases where tests reduce hallucination, add noise, or improve path fidelity.
5. Robustness: rerun with at least two local LLM families if time permits.

## Completed Run

The first complete run used `qwen2.5-coder:1.5b` on all 130 prompts. It produced 65 paired comparisons.

- Parse success: 64/65 without tests and 63/65 with tests.
- Mean composite score increased from 0.4146 to 0.5660.
- Mean test-path mention accuracy increased from 0.0139 to 0.8756.
- Mean behavior coverage decreased from 0.3037 to 0.2799.
- Mean unsupported behavior rate increased from 0.1110 to 0.1434.
- Mean missing flow-step rate increased from 0.4951 to 0.5951.

The current interpretation is an evidence-routing effect: test evidence makes the model cite or route to test files, but it does not guarantee better behavioral recovery.

Representative qualitative cases are stored in `results/qualitative_test_evidence_cases_qwen2.5-coder_1.5b_full.csv`.

## Reproduction Commands

```bash
python3 scripts/prepare_test_evidence_packs.py
python3 scripts/run_local_model.py --model qwen2.5-coder:1.5b --max-tasks 5
python3 scripts/score_test_evidence_outputs.py results/with_without_test_outputs_qwen2.5-coder_1.5b.jsonl
python3 scripts/summarize_test_evidence_results.py
python3 scripts/extract_qualitative_cases.py
```

Remove `--max-tasks` for the full run.
