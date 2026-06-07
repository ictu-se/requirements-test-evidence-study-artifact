import argparse
import csv
import json
import random
import re
import socket
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "results"
PROMPTS = PROJECT / "prompts"
csv.field_size_limit(sys.maxsize)


SYSTEM = (
    "You are auditing requirements-recovery outputs. Return strict JSON only. "
    "Do not reward a prediction for copying file paths unless it recovers user-visible behavior."
)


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


def clean(text):
    text = text or ""
    text = re.sub(r"\x1b\[[0-?]*[ -/]*[@-~]", "", text)
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", text)
    return text.strip()


def compact(text, limit):
    text = clean(str(text or "")).replace("\r", " ").strip()
    return text if len(text) <= limit else text[:limit] + "\n...[truncated]..."


def extract_json(text):
    text = clean(text)
    try:
        value = json.loads(text)
        return value if isinstance(value, dict) else None
    except json.JSONDecodeError:
        pass
    start, end = text.find("{"), text.rfind("}")
    if start >= 0 and end > start:
        try:
            value = json.loads(text[start:end + 1])
            return value if isinstance(value, dict) else None
        except json.JSONDecodeError:
            return None
    return None


def run_ollama(model, prompt, host, timeout):
    payload = json.dumps({
        "model": model,
        "prompt": SYSTEM + "\n\n" + prompt,
        "stream": False,
        "format": "json",
        "options": {"temperature": 0},
    }).encode("utf-8")
    req = urllib.request.Request(
        host.rstrip("/") + "/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    started = time.time()
    with urllib.request.urlopen(req, timeout=timeout) as response:
        body = json.loads(response.read().decode("utf-8"))
    return clean(body.get("response", "")), time.time() - started


def prompt_for(pack, output):
    gold = {
        "actor": pack["actor"],
        "use_case_name": pack["use_case_name"],
        "description": pack["description"],
        "main_flow": pack["main_flow"],
    }
    instruction = {
        "task": "Judge how well the prediction recovers the gold user-visible use case.",
        "scales": {
            "behavior_alignment": "0=no relevant user-visible behavior, 1=partial/ambiguous, 2=mostly correct and specific",
            "flow_coverage": "0=misses most flow steps, 1=some steps, 2=most steps",
            "unsupported_behavior": "0=no unsupported behavior, 1=minor unsupported detail, 2=major unsupported behavior",
            "trace_grounding": "0=no useful evidence paths, 1=some plausible paths, 2=strong specific evidence paths",
        },
        "return_json_keys": [
            "behavior_alignment",
            "flow_coverage",
            "unsupported_behavior",
            "trace_grounding",
            "brief_reason",
        ],
        "gold": gold,
        "prediction": compact(output.get("stdout", ""), 3500),
    }
    return json.dumps(instruction, ensure_ascii=False, indent=2)


def sample_rows(metrics, outputs, packs, max_items, seed):
    by_condition = defaultdict(list)
    for row in metrics:
        by_condition[row["condition"]].append(row)
    rng = random.Random(seed)
    selected = []
    per_condition = max(1, max_items // len(by_condition))
    for condition, rows in sorted(by_condition.items()):
        rows = list(rows)
        rng.shuffle(rows)
        selected.extend(rows[:per_condition])
    selected = selected[:max_items]
    out = []
    for row in selected:
        key = (row["task_id"], row["condition"])
        if key in outputs and key in packs:
            out.append((row, outputs[key], packs[key]))
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--target-model-slug", default="qwen2.5-coder_14b")
    parser.add_argument("--judge-model", default="qwen2.5-coder:7b")
    parser.add_argument("--max-items", type=int, default=50)
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--ollama-host", default="http://127.0.0.1:11434")
    parser.add_argument("--seed", type=int, default=11)
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    metrics = read_csv(RESULTS / f"strict_ablation_metrics_{args.target_model_slug}.csv")
    outputs = {
        (row["task_id"], row["condition"]): row
        for row in load_jsonl(RESULTS / f"strict_ablation_outputs_{args.target_model_slug}.jsonl")
    }
    packs = {
        (row["task_id"], row["condition"]): row
        for row in load_jsonl(PROMPTS / "strict_test_evidence_ablation_prompt_packs.jsonl")
    }
    out_path = Path(args.out) if args.out else RESULTS / f"llm_judge_metric_audit_{args.target_model_slug}_by_{args.judge_model.replace(':', '_')}.csv"
    completed = set()
    rows = []
    if out_path.exists():
        rows = read_csv(out_path)
        completed = {(row["task_id"], row["condition"]) for row in rows}

    selected = sample_rows(metrics, outputs, packs, args.max_items, args.seed)
    for index, (metric_row, output, pack) in enumerate(selected, start=1):
        key = (metric_row["task_id"], metric_row["condition"])
        if key in completed:
            continue
        print(f"[{index}/{len(selected)}] {metric_row['condition']} {metric_row['task_id']}", flush=True)
        try:
            stdout, elapsed = run_ollama(args.judge_model, prompt_for(pack, output), args.ollama_host, args.timeout)
            parsed = extract_json(stdout)
        except (urllib.error.URLError, TimeoutError, socket.timeout, json.JSONDecodeError) as exc:
            stdout = f"judge_error: {exc}"
            elapsed = args.timeout
            parsed = None
        judged = {
            "target_model_slug": args.target_model_slug,
            "judge_model": args.judge_model,
            "task_id": metric_row["task_id"],
            "condition": metric_row["condition"],
            "repository_folder": metric_row["repository_folder"],
            "use_case_name": metric_row["use_case_name"],
            "metric_behavior_coverage": metric_row["behavior_coverage"],
            "metric_missing_flow_step_rate": metric_row["missing_flow_step_rate"],
            "metric_unsupported_behavior_rate": metric_row["unsupported_behavior_rate"],
            "metric_test_path_mention_accuracy": metric_row["test_path_mention_accuracy"],
            "judge_parse_ok": int(parsed is not None),
            "judge_behavior_alignment": parsed.get("behavior_alignment", "") if parsed else "",
            "judge_flow_coverage": parsed.get("flow_coverage", "") if parsed else "",
            "judge_unsupported_behavior": parsed.get("unsupported_behavior", "") if parsed else "",
            "judge_trace_grounding": parsed.get("trace_grounding", "") if parsed else "",
            "judge_brief_reason": parsed.get("brief_reason", "") if parsed else "",
            "judge_elapsed_sec": f"{elapsed:.3f}",
            "judge_raw": compact(stdout, 1000),
        }
        rows.append(judged)
        write_csv(out_path, rows)
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
