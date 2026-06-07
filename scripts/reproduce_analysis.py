#!/usr/bin/env python3
"""Reproduce analysis tables from the archived prompt packs and raw outputs.

This script does not call an LLM. It rebuilds metric CSV files, condition
summaries, paired statistical tests, repository heterogeneity tables, and the
LLM-judge audit summary from the archived artifacts.
"""

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
PROMPTS = ROOT / "prompts"
RESULTS = ROOT / "results"
OUT = ROOT / "reproduced_results"


STRICT_MODELS = [
    "deepseek-coder_6.7b",
    "qwen2.5-coder_7b",
    "qwen2.5-coder_14b",
    "qwen2.5-coder_32b",
]

WITH_WITHOUT_MODELS = [
    ("qwen2.5-coder_1.5b_full", "qwen2.5-coder:1.5b"),
    ("qwen2.5-coder_3b_full", "qwen2.5-coder:3b"),
]


def run(*args):
    print("+", " ".join(str(arg) for arg in args), flush=True)
    subprocess.run([str(arg) for arg in args], cwd=ROOT, check=True)


def score_with_without():
    packs = PROMPTS / "with_without_test_prompt_packs.jsonl"
    for slug, model in WITH_WITHOUT_MODELS:
        metrics = OUT / f"test_evidence_impact_metrics_{slug}.csv"
        pairs = OUT / f"test_evidence_paired_deltas_{slug}.csv"
        run(
            PYTHON,
            "scripts/score_test_evidence_outputs.py",
            RESULTS / f"with_without_test_outputs_{slug}.jsonl",
            "--packs",
            packs,
            "--out",
            metrics,
            "--paired-out",
            pairs,
        )
        run(
            PYTHON,
            "scripts/summarize_test_evidence_results.py",
            "--metrics",
            metrics,
            "--pairs",
            pairs,
            "--out-condition",
            OUT / f"condition_summary_{slug}.csv",
            "--out-deltas",
            OUT / f"paired_delta_summary_{slug}.csv",
            "--out-md",
            OUT / f"TEST_EVIDENCE_IMPACT_SUMMARY_{slug}.md",
            "--model",
            model,
        )


def score_strict_ablation():
    packs = PROMPTS / "strict_test_evidence_ablation_prompt_packs.jsonl"
    for slug in STRICT_MODELS:
        metrics = OUT / f"strict_ablation_metrics_{slug}.csv"
        paired = OUT / f"strict_ablation_paired_{slug}.csv"
        run(
            PYTHON,
            "scripts/score_test_evidence_outputs.py",
            RESULTS / f"strict_ablation_outputs_{slug}.jsonl",
            "--packs",
            packs,
            "--out",
            metrics,
            "--paired-out",
            paired,
        )
        run(
            PYTHON,
            "scripts/summarize_condition_ablation.py",
            metrics,
            "--baseline",
            "without_tests",
            "--out-condition",
            OUT / f"strict_ablation_condition_summary_{slug}.csv",
            "--out-delta",
            OUT / f"strict_ablation_delta_summary_{slug}.csv",
            "--out-md",
            OUT / f"STRICT_ABLATION_SUMMARY_{slug}.md",
        )

    run(
        PYTHON,
        "scripts/analyze_strict_statistics.py",
        "--results-dir",
        OUT,
        "--glob",
        "strict_ablation_metrics_*.csv",
        "--out",
        OUT / "strict_paired_statistical_tests.csv",
        "--out-md",
        OUT / "STRICT_PAIRED_STATISTICAL_TESTS.md",
    )
    run(
        PYTHON,
        "scripts/analyze_repository_heterogeneity.py",
        "--results-dir",
        OUT,
        "--glob",
        "strict_ablation_metrics_*.csv",
        "--out-model-repo",
        OUT / "strict_repository_heterogeneity_by_model.csv",
        "--out-aggregate",
        OUT / "strict_repository_heterogeneity_cross_model.csv",
        "--out-md",
        OUT / "STRICT_REPOSITORY_HETEROGENEITY.md",
    )
    for slug in ["qwen2.5-coder_14b", "qwen2.5-coder_32b"]:
        run(
            PYTHON,
            "scripts/extract_strict_qualitative_cases.py",
            "--model-slug",
            slug,
            "--results-dir",
            OUT,
            "--packs",
            packs,
            "--out",
            OUT / f"strict_qualitative_cases_{slug}.csv",
        )


def summarize_judge_audit():
    run(
        PYTHON,
        "scripts/summarize_llm_judge_audit.py",
        RESULTS / "llm_judge_metric_audit_qwen2.5-coder_14b_by_qwen2.5-coder_7b.csv",
        "--out-condition",
        OUT / "llm_judge_audit_condition_summary_qwen2.5-coder_14b.csv",
        "--out-md",
        OUT / "LLM_JUDGE_METRIC_AUDIT_SUMMARY_qwen2.5-coder_14b.md",
    )


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    score_with_without()
    score_strict_ablation()
    summarize_judge_audit()
    print(f"\nReproduced analysis files written to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
