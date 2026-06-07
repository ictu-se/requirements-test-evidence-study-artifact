import argparse
import csv
import statistics
import sys
from collections import defaultdict
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "results"
csv.field_size_limit(sys.maxsize)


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


def as_float(row, key):
    try:
        return float(row.get(key, ""))
    except ValueError:
        return None


def mean(values):
    values = [v for v in values if v is not None]
    return sum(values) / len(values) if values else 0.0


def f(value):
    return f"{value:.4f}"


def corr(xs, ys):
    pairs = [(x, y) for x, y in zip(xs, ys) if x is not None and y is not None]
    if len(pairs) < 3:
        return 0.0
    mx = sum(x for x, _ in pairs) / len(pairs)
    my = sum(y for _, y in pairs) / len(pairs)
    num = sum((x - mx) * (y - my) for x, y in pairs)
    denx = sum((x - mx) ** 2 for x, _ in pairs) ** 0.5
    deny = sum((y - my) ** 2 for _, y in pairs) ** 0.5
    return num / (denx * deny) if denx and deny else 0.0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("audit_csv")
    parser.add_argument("--out-condition", default=str(RESULTS / "llm_judge_audit_condition_summary.csv"))
    parser.add_argument("--out-md", default=str(RESULTS / "LLM_JUDGE_METRIC_AUDIT_SUMMARY.md"))
    args = parser.parse_args()

    rows = read_csv(args.audit_csv)
    by_condition = defaultdict(list)
    for row in rows:
        by_condition[row["condition"]].append(row)
    condition_rows = []
    for condition, values in sorted(by_condition.items()):
        condition_rows.append({
            "condition": condition,
            "n": len(values),
            "parse_ok": sum(row["judge_parse_ok"] == "1" for row in values),
            "mean_metric_behavior_coverage": f(mean(as_float(row, "metric_behavior_coverage") for row in values)),
            "mean_metric_test_path_mention_accuracy": f(mean(as_float(row, "metric_test_path_mention_accuracy") for row in values)),
            "mean_judge_behavior_alignment": f(mean(as_float(row, "judge_behavior_alignment") for row in values)),
            "mean_judge_flow_coverage": f(mean(as_float(row, "judge_flow_coverage") for row in values)),
            "mean_judge_unsupported_behavior": f(mean(as_float(row, "judge_unsupported_behavior") for row in values)),
            "mean_judge_trace_grounding": f(mean(as_float(row, "judge_trace_grounding") for row in values)),
        })
    write_csv(Path(args.out_condition), condition_rows)

    behavior_corr = corr(
        [as_float(row, "metric_behavior_coverage") for row in rows],
        [as_float(row, "judge_behavior_alignment") for row in rows],
    )
    trace_corr = corr(
        [as_float(row, "metric_test_path_mention_accuracy") for row in rows],
        [as_float(row, "judge_trace_grounding") for row in rows],
    )
    unsupported_corr = corr(
        [as_float(row, "metric_unsupported_behavior_rate") for row in rows],
        [as_float(row, "judge_unsupported_behavior") for row in rows],
    )

    lines = [
        "# LLM Judge Metric Audit Summary",
        "",
        "This audit samples strict-run predictions and asks a local LLM judge to rate behavior alignment, flow coverage, unsupported behavior, and trace grounding against the gold annotation. It is not used as ground truth; it checks whether the lexical metrics point in the same broad direction as an independent semantic judge.",
        "",
        f"- Audit rows: {len(rows)}",
        f"- Judge parse OK: {sum(row['judge_parse_ok'] == '1' for row in rows)}/{len(rows)}",
        f"- Pearson correlation between lexical behavior coverage and judge behavior alignment: {f(behavior_corr)}",
        f"- Pearson correlation between test-path mention accuracy and judge trace grounding: {f(trace_corr)}",
        f"- Pearson correlation between unsupported-behavior rate and judge unsupported behavior: {f(unsupported_corr)}",
        "",
        "## Condition Means",
        "",
        "| Condition | n | Judge behavior | Judge flow | Judge unsupported | Judge trace | Metric behavior | Metric test-path |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in condition_rows:
        lines.append(
            f"| `{row['condition']}` | {row['n']} | {row['mean_judge_behavior_alignment']} | "
            f"{row['mean_judge_flow_coverage']} | {row['mean_judge_unsupported_behavior']} | "
            f"{row['mean_judge_trace_grounding']} | {row['mean_metric_behavior_coverage']} | "
            f"{row['mean_metric_test_path_mention_accuracy']} |"
        )
    Path(args.out_md).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {args.out_condition}")
    print(f"Wrote {args.out_md}")


if __name__ == "__main__":
    main()
