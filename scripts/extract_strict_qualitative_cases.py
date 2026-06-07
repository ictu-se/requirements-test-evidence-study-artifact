import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "results"
PROMPTS = PROJECT / "prompts"
csv.field_size_limit(sys.maxsize)


def load_jsonl(path):
    with Path(path).open("r", encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def read_csv(path):
    with Path(path).open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0].keys()) if rows else []
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def compact(value, limit=1200):
    text = str(value or "").replace("\r", " ").replace("\n", " ").strip()
    return text if len(text) <= limit else text[:limit] + "..."


def as_float(row, key):
    try:
        return float(row.get(key, 0) or 0)
    except ValueError:
        return 0.0


def select_cases(metrics):
    by_task = defaultdict(dict)
    for row in metrics:
        by_task[row["task_id"]][row["condition"]] = row
    candidates = []
    for task_id, grouped in by_task.items():
        if "without_tests" not in grouped:
            continue
        base = grouped["without_tests"]
        for condition in ["test_paths_only", "full_tests", "test_snippets_only"]:
            if condition not in grouped:
                continue
            test = grouped[condition]
            row = {
                "task_id": task_id,
                "condition": condition,
                "repository_folder": test["repository_folder"],
                "use_case_name": test["use_case_name"],
                "delta_composite_score": as_float(test, "composite_score") - as_float(base, "composite_score"),
                "delta_behavior_coverage": as_float(test, "behavior_coverage") - as_float(base, "behavior_coverage"),
                "delta_test_path_mention_accuracy": as_float(test, "test_path_mention_accuracy") - as_float(base, "test_path_mention_accuracy"),
                "delta_unsupported_behavior_rate": as_float(test, "unsupported_behavior_rate") - as_float(base, "unsupported_behavior_rate"),
                "delta_missing_flow_step_rate": as_float(test, "missing_flow_step_rate") - as_float(base, "missing_flow_step_rate"),
            }
            candidates.append(row)

    selectors = [
        ("paths_largest_grounding_gain", lambda r: r["condition"] == "test_paths_only", lambda r: (r["delta_test_path_mention_accuracy"], r["delta_composite_score"]), True),
        ("paths_best_composite_gain", lambda r: r["condition"] == "test_paths_only", lambda r: (r["delta_composite_score"], r["delta_behavior_coverage"]), True),
        ("paths_behavior_loss_despite_grounding", lambda r: r["condition"] == "test_paths_only", lambda r: (r["delta_test_path_mention_accuracy"], -r["delta_behavior_coverage"]), True),
        ("full_tests_unsupported_increase", lambda r: r["condition"] == "full_tests", lambda r: (r["delta_unsupported_behavior_rate"], r["delta_test_path_mention_accuracy"]), True),
        ("snippets_composite_loss", lambda r: r["condition"] == "test_snippets_only", lambda r: (r["delta_composite_score"], -r["delta_unsupported_behavior_rate"]), False),
        ("full_tests_best_case", lambda r: r["condition"] == "full_tests", lambda r: (r["delta_composite_score"], r["delta_test_path_mention_accuracy"]), True),
    ]
    picked = []
    seen = set()
    for label, predicate, key, reverse in selectors:
        pool = [row for row in candidates if predicate(row)]
        for row in sorted(pool, key=key, reverse=reverse):
            unique = (row["task_id"], row["condition"])
            if unique not in seen:
                seen.add(unique)
                picked.append((label, row))
                break
    return picked


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-slug", default="qwen2.5-coder_14b")
    parser.add_argument("--packs", default=str(PROMPTS / "strict_test_evidence_ablation_prompt_packs.jsonl"))
    parser.add_argument("--results-dir", default=str(RESULTS))
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    results_dir = Path(args.results_dir)
    metrics_path = results_dir / f"strict_ablation_metrics_{args.model_slug}.csv"
    outputs_path = RESULTS / f"strict_ablation_outputs_{args.model_slug}.jsonl"
    out_path = Path(args.out) if args.out else RESULTS / f"strict_qualitative_cases_{args.model_slug}.csv"

    metrics = read_csv(metrics_path)
    packs = {(row["task_id"], row["condition"]): row for row in load_jsonl(args.packs)}
    outputs = {(row["task_id"], row["condition"]): row for row in load_jsonl(outputs_path)}

    rows = []
    for label, case in select_cases(metrics):
        task_id = case["task_id"]
        condition = case["condition"]
        pack = packs[(task_id, condition)]
        baseline = outputs.get((task_id, "without_tests"), {})
        test = outputs.get((task_id, condition), {})
        rows.append({
            "case_type": label,
            "model_slug": args.model_slug,
            **case,
            "actor": pack.get("actor", ""),
            "gold_main_flow": compact(" | ".join(pack.get("main_flow", [])), 900),
            "code_paths": compact(" | ".join(pack.get("code_paths", [])), 800),
            "api_paths": compact(" | ".join(pack.get("api_paths", [])), 800),
            "test_paths": compact(" | ".join(pack.get("test_paths", [])), 1000),
            "without_tests_output": compact(baseline.get("stdout", ""), 1500),
            "condition_output": compact(test.get("stdout", ""), 1500),
        })
    write_csv(out_path, rows)
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
