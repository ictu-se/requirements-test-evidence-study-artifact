# Requirements-to-Test Evidence Study Artifact

This repository contains the reproducibility package for a study on whether test artifacts help local code LLMs recover user-visible behavior from software repositories.

The package includes code, prompt packs, raw model outputs, metric files, and summary tables. It intentionally excludes manuscript sources, submission files, publisher templates, and journal-selection notes.

## Contents

- `scripts/`: data preparation, local-model execution, scoring, summarization, paired statistics, repository heterogeneity, qualitative-case extraction, and judge-audit scripts.
- `prompts/`: archived prompt packs used for the reported runs.
- `results/`: archived raw outputs, metric CSV files, paired deltas, summary tables, qualitative cases, and judge-audit files.
- `docs/EXPERIMENT_PROTOCOL.md`: experiment protocol and command-level notes.
- `reproduced_results/`: generated when running the reproduction script; not tracked by default.

## Quick Reproduction Without Running LLMs

The archived raw outputs are included, so the main analysis can be reproduced without downloading models:

```bash
python3 scripts/reproduce_analysis.py
```

This rebuilds metrics and summaries under `reproduced_results/`.

## Optional Full Rerun With Local Models

The original LLM runs used local Ollama models. Install Ollama and pull the models you want to rerun, for example:

```bash
ollama pull qwen2.5-coder:7b
ollama pull deepseek-coder:6.7b
ollama pull qwen2.5-coder:14b
ollama pull qwen2.5-coder:32b
```

Then run:

```bash
bash scripts/run_strict_overnight_ablation.sh
```

The runner resumes partially completed JSONL outputs and writes logs under `logs/`.

## Main Archived Experiments

- Paired with/without test evidence runs for `qwen2.5-coder:1.5b` and `qwen2.5-coder:3b`.
- Strict five-condition ablation for `qwen2.5-coder:7b`, `deepseek-coder:6.7b`, `qwen2.5-coder:14b`, and `qwen2.5-coder:32b`.
- Repository-level heterogeneity analysis across 10 repositories.
- Local LLM-as-judge metric audit over a stratified subset of strict outputs.

## Notes on Data

Prompt packs contain selected repository paths, code evidence snippets, test paths, test names, and gold use-case annotations needed for scoring. The raw repository clones are not required for reproducing the archived analysis from raw model outputs. Regenerating prompt packs from scratch requires the original annotated dataset and candidate repository checkout layout described in `docs/EXPERIMENT_PROTOCOL.md`.

## License

Code and documentation in this artifact are released under the MIT License. Third-party repository snippets contained in prompt packs are included only as research evidence excerpts for reproducibility.
