import argparse
import csv
import json
import sys
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "results"
PROMPTS = PROJECT / "prompts"
csv.field_size_limit(sys.maxsize)


def load_jsonl(path):
    rows = []
    with Path(path).open("r", encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                rows.append(json.loads(line))
    return rows


def load_csv(path):
    with Path(path).open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def as_float(row, key):
    try:
        return float(row.get(key, 0) or 0)
    except ValueError:
        return 0.0


def compact(value, limit=900):
    text = str(value or "").replace("\r", " ").replace("\n", " ").strip()
    return text[:limit] + "..." if len(text) > limit else text


def select_cases(pairs):
    selectors = [
        (
            "largest_overall_gain",
            lambda r: (
                as_float(r, "delta_composite_score"),
                as_float(r, "delta_behavior_coverage"),
                -as_float(r, "delta_unsupported_behavior_rate"),
            ),
            True,
        ),
        (
            "behavior_gain",
            lambda r: (
                as_float(r, "delta_behavior_coverage"),
                -as_float(r, "delta_missing_flow_step_rate"),
                as_float(r, "delta_composite_score"),
            ),
            True,
        ),
        (
            "evidence_routing_without_behavior_gain",
            lambda r: (
                as_float(r, "delta_test_path_mention_accuracy"),
                -as_float(r, "delta_behavior_coverage"),
                as_float(r, "delta_missing_flow_step_rate"),
            ),
            True,
        ),
        (
            "unsupported_behavior_increase",
            lambda r: (
                as_float(r, "delta_unsupported_behavior_rate"),
                as_float(r, "delta_test_path_mention_accuracy"),
                -as_float(r, "delta_behavior_coverage"),
            ),
            True,
        ),
        (
            "largest_overall_loss",
            lambda r: (
                as_float(r, "delta_composite_score"),
                as_float(r, "delta_behavior_coverage"),
                -as_float(r, "delta_unsupported_behavior_rate"),
            ),
            False,
        ),
    ]
    picked = []
    seen = set()
    for label, key, reverse in selectors:
        ordered = sorted(pairs, key=key, reverse=reverse)
        for row in ordered:
            task_id = row["task_id"]
            if task_id not in seen:
                seen.add(task_id)
                picked.append((label, row))
                break
    return picked


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--pairs",
        default=str(RESULTS / "test_evidence_paired_deltas_qwen2.5-coder_1.5b_full.csv"),
    )
    parser.add_argument(
        "--outputs",
        default=str(RESULTS / "with_without_test_outputs_qwen2.5-coder_1.5b_full.jsonl"),
    )
    parser.add_argument(
        "--packs",
        default=str(PROMPTS / "with_without_test_prompt_packs.jsonl"),
    )
    parser.add_argument(
        "--out",
        default=str(RESULTS / "qualitative_test_evidence_cases_qwen2.5-coder_1.5b_full.csv"),
    )
    args = parser.parse_args()

    pairs = load_csv(args.pairs)
    outputs = {(row["task_id"], row["condition"]): row for row in load_jsonl(args.outputs)}
    packs = {(row["task_id"], row["condition"]): row for row in load_jsonl(args.packs)}

    rows = []
    for label, pair in select_cases(pairs):
        task_id = pair["task_id"]
        with_pack = packs[(task_id, "with_tests")]
        without_out = outputs.get((task_id, "without_tests"), {})
        with_out = outputs.get((task_id, "with_tests"), {})
        rows.append({
            "case_type": label,
            "task_id": task_id,
            "repository_folder": pair["repository_folder"],
            "use_case_name": pair["use_case_name"],
            "delta_composite_score": pair["delta_composite_score"],
            "delta_behavior_coverage": pair["delta_behavior_coverage"],
            "delta_path_fidelity": pair["delta_path_fidelity"],
            "delta_test_path_mention_accuracy": pair["delta_test_path_mention_accuracy"],
            "delta_unsupported_behavior_rate": pair["delta_unsupported_behavior_rate"],
            "delta_missing_flow_step_rate": pair["delta_missing_flow_step_rate"],
            "actor": with_pack.get("actor", ""),
            "main_flow": compact(" | ".join(with_pack.get("main_flow", [])), 700),
            "code_paths": compact(" | ".join(with_pack.get("code_paths", [])), 700),
            "api_paths": compact(" | ".join(with_pack.get("api_paths", [])), 700),
            "test_paths": compact(" | ".join(with_pack.get("test_paths", [])), 700),
            "without_tests_output": compact(without_out.get("stdout", ""), 1200),
            "with_tests_output": compact(with_out.get("stdout", ""), 1200),
        })

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else [])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
