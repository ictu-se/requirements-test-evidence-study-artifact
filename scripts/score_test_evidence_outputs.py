import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
PROMPTS = PROJECT / "prompts"
RESULTS = PROJECT / "results"
csv.field_size_limit(sys.maxsize)


def load_jsonl(path):
    rows = []
    with Path(path).open("r", encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                rows.append(json.loads(line))
    return rows


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else []
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def extract_json(text):
    if isinstance(text, dict):
        return text
    if not text:
        return None
    text = clean_terminal_text(str(text)).strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
    try:
        parsed = json.loads(text)
        return parsed if isinstance(parsed, dict) else None
    except json.JSONDecodeError:
        pass
    start, end = text.find("{"), text.rfind("}")
    if start >= 0 and end > start:
        try:
            parsed = json.loads(text[start:end + 1])
            return parsed if isinstance(parsed, dict) else None
        except json.JSONDecodeError:
            return None
    return None


def clean_terminal_text(text):
    text = text or ""
    text = re.sub(r"\x1b\[[0-?]*[ -/]*[@-~]", "", text)
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", text)
    return text


def norm(text):
    return re.sub(r"[^a-z0-9]+", " ", str(text or "").lower()).strip()


def tokens(text):
    return {t for t in norm(text).split() if len(t) > 2}


def jaccard(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def as_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item) for item in value if str(item).strip()]
    if isinstance(value, dict):
        flattened = []
        for key, item in value.items():
            if isinstance(item, list):
                flattened.extend(str(x) for x in item)
            else:
                flattened.append(f"{key}: {item}")
        return [item for item in flattened if item.strip()]
    return [part.strip() for part in re.split(r"\s*\|\s*", str(value)) if part.strip()]


def path_hit(pred, gold):
    pred = str(pred or "").strip().strip("`'\"").replace("\\", "/")
    gold = str(gold or "").strip().strip("`'\"").replace("\\", "/")
    if not pred or not gold:
        return False
    return pred == gold or pred.endswith("/" + gold) or gold.endswith("/" + pred) or pred in gold or gold in pred


def behavior_claims(parsed):
    claims = as_list(parsed.get("behavior_claims")) if parsed else []
    if claims:
        return claims
    pieces = []
    if parsed:
        pieces.extend(as_list(parsed.get("main_flow")))
        pieces.append(str(parsed.get("description", "")))
    return [piece for piece in pieces if piece.strip()]


def score_output(output, oracle):
    parsed = extract_json(output.get("stdout") or output.get("output") or output.get("response") or output.get("raw_output"))
    gold_steps = oracle["main_flow"]
    gold_behavior = tokens(" ".join([oracle["description"], " ".join(gold_steps)]))
    claims = behavior_claims(parsed)
    pred_behavior = tokens(" ".join(claims))
    step_hits = 0
    for step in gold_steps:
        step_tok = tokens(step)
        if step_tok and any(jaccard(step_tok, tokens(claim)) >= 0.25 for claim in claims):
            step_hits += 1
    missing_flow_step_rate = 1 - (step_hits / len(gold_steps)) if gold_steps else 0.0

    pred_paths = as_list(parsed.get("evidence_paths")) if parsed else []
    pred_test_mentions = as_list(parsed.get("test_path_mentions")) if parsed else []
    gold_code_api = oracle["code_paths"] + oracle["api_paths"]
    gold_tests = oracle["test_paths"]
    path_fidelity = (
        sum(1 for path in gold_code_api if any(path_hit(pred, path) for pred in pred_paths)) / len(gold_code_api)
        if gold_code_api else 0.0
    )
    test_path_mention_accuracy = (
        sum(1 for path in gold_tests if any(path_hit(pred, path) for pred in pred_paths + pred_test_mentions)) / len(gold_tests)
        if gold_tests else 0.0
    )

    unsupported_warnings = as_list(parsed.get("unsupported_behavior_warnings")) if parsed else []
    unsupported_claims = 0
    for claim in claims:
        claim_tokens = tokens(claim)
        if claim_tokens and jaccard(claim_tokens, gold_behavior) < 0.08:
            unsupported_claims += 1
    unsupported_behavior_rate = unsupported_claims / len(claims) if claims else 1.0
    actor_match = int(parsed is not None and norm(parsed.get("actor", "")) == norm(oracle["actor"]))
    name_similarity = jaccard(tokens(parsed.get("use_case_name", "") if parsed else ""), tokens(oracle["use_case_name"]))
    behavior_coverage = jaccard(pred_behavior, gold_behavior)
    composite = (
        0.25 * behavior_coverage
        + 0.20 * (1 - missing_flow_step_rate)
        + 0.20 * path_fidelity
        + 0.20 * test_path_mention_accuracy
        + 0.10 * (1 - unsupported_behavior_rate)
        + 0.05 * actor_match
    )
    return {
        "parse_ok": int(parsed is not None),
        "actor_match": actor_match,
        "name_similarity": name_similarity,
        "behavior_coverage": behavior_coverage,
        "path_fidelity": path_fidelity,
        "test_path_mention_accuracy": test_path_mention_accuracy,
        "unsupported_behavior_rate": unsupported_behavior_rate,
        "missing_flow_step_rate": missing_flow_step_rate,
        "unsupported_warning_count": len(unsupported_warnings),
        "claim_count": len(claims),
        "composite_score": composite,
    }


def paired_summary(metric_rows):
    by_task = defaultdict(dict)
    for row in metric_rows:
        by_task[row["task_id"]][row["condition"]] = row
    pairs = []
    for task_id, rows in by_task.items():
        if "without_tests" not in rows or "with_tests" not in rows:
            continue
        base = rows["without_tests"]
        test = rows["with_tests"]
        pair = {
            "task_id": task_id,
            "repository_folder": test["repository_folder"],
            "use_case_name": test["use_case_name"],
        }
        for metric in [
            "behavior_coverage",
            "path_fidelity",
            "test_path_mention_accuracy",
            "unsupported_behavior_rate",
            "missing_flow_step_rate",
            "composite_score",
        ]:
            pair[f"without_{metric}"] = base[metric]
            pair[f"with_{metric}"] = test[metric]
            pair[f"delta_{metric}"] = float(test[metric]) - float(base[metric])
        pairs.append(pair)
    return pairs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("outputs_jsonl")
    parser.add_argument("--packs", default=str(PROMPTS / "with_without_test_prompt_packs.jsonl"))
    parser.add_argument("--out", default=str(RESULTS / "test_evidence_impact_metrics.csv"))
    parser.add_argument("--paired-out", default=str(RESULTS / "test_evidence_paired_deltas.csv"))
    args = parser.parse_args()

    packs = {(row["task_id"], row["condition"]): row for row in load_jsonl(args.packs)}
    outputs = load_jsonl(args.outputs_jsonl)
    metric_rows = []
    for output in outputs:
        key = (output["task_id"], output["condition"])
        oracle = packs[key]
        metrics = score_output(output, oracle)
        metric_rows.append({
            "task_id": output["task_id"],
            "condition": output["condition"],
            "model": output.get("model", ""),
            "repository_folder": oracle["repository_folder"],
            "use_case_name": oracle["use_case_name"],
            **metrics,
        })
    write_csv(Path(args.out), metric_rows)
    write_csv(Path(args.paired_out), paired_summary(metric_rows))
    print(f"Wrote {len(metric_rows)} metric rows to {args.out}")
    print(f"Wrote paired deltas to {args.paired_out}")


if __name__ == "__main__":
    main()
