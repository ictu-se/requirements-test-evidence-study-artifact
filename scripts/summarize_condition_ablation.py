import argparse
import csv
import statistics
import sys
from collections import defaultdict
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "results"
csv.field_size_limit(sys.maxsize)


METRICS = [
    "parse_ok",
    "behavior_coverage",
    "path_fidelity",
    "test_path_mention_accuracy",
    "unsupported_behavior_rate",
    "missing_flow_step_rate",
    "composite_score",
]


def read_csv(path):
    with Path(path).open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else []
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def mean(rows, metric):
    return sum(float(row[metric]) for row in rows) / len(rows) if rows else 0.0


def fmt(value):
    return f"{value:.4f}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("metrics_csv")
    parser.add_argument("--baseline", default="without_tests")
    parser.add_argument("--out-condition", default=str(RESULTS / "ablation_condition_summary.csv"))
    parser.add_argument("--out-delta", default=str(RESULTS / "ablation_delta_summary.csv"))
    parser.add_argument("--out-md", default=str(RESULTS / "ABLATION_SUMMARY.md"))
    args = parser.parse_args()

    rows = read_csv(args.metrics_csv)
    by_condition = defaultdict(list)
    by_task = defaultdict(dict)
    model = rows[0].get("model", "") if rows else ""
    for row in rows:
        by_condition[row["condition"]].append(row)
        by_task[row["task_id"]][row["condition"]] = row

    condition_rows = []
    for condition, condition_rows_raw in sorted(by_condition.items()):
        condition_rows.append({
            "model": model,
            "condition": condition,
            "n": len(condition_rows_raw),
            **{f"mean_{metric}": fmt(mean(condition_rows_raw, metric)) for metric in METRICS},
        })
    write_csv(Path(args.out_condition), condition_rows)

    delta_rows = []
    for condition in sorted(by_condition):
        if condition == args.baseline:
            continue
        paired = [
            (conditions[args.baseline], conditions[condition])
            for conditions in by_task.values()
            if args.baseline in conditions and condition in conditions
        ]
        for metric in METRICS[1:]:
            values = [float(test[metric]) - float(base[metric]) for base, test in paired]
            delta_rows.append({
                "model": model,
                "condition": condition,
                "metric": metric,
                "n": len(values),
                "mean_delta": fmt(sum(values) / len(values)) if values else "0.0000",
                "median_delta": fmt(statistics.median(values)) if values else "0.0000",
                "positive": sum(value > 0 for value in values),
                "negative": sum(value < 0 for value in values),
                "zero": sum(value == 0 for value in values),
            })
    write_csv(Path(args.out_delta), delta_rows)

    lines = [
        "# Test Evidence Ablation Summary",
        "",
        f"Model: `{model}`.",
        "",
        "## Condition Means",
        "",
        "| Condition | Behavior coverage | Path fidelity | Test-path accuracy | Unsupported rate | Missing-flow rate | Composite |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in condition_rows:
        lines.append(
            "| {condition} | {mean_behavior_coverage} | {mean_path_fidelity} | "
            "{mean_test_path_mention_accuracy} | {mean_unsupported_behavior_rate} | "
            "{mean_missing_flow_step_rate} | {mean_composite_score} |".format(**row)
        )
    lines.extend([
        "",
        f"## Paired Deltas Against `{args.baseline}`",
        "",
        "| Condition | Metric | Mean delta | Median delta | Positive | Negative | Zero |",
        "|---|---|---:|---:|---:|---:|---:|",
    ])
    for row in delta_rows:
        lines.append(
            f"| {row['condition']} | {row['metric']} | {row['mean_delta']} | "
            f"{row['median_delta']} | {row['positive']} | {row['negative']} | {row['zero']} |"
        )
    Path(args.out_md).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {args.out_condition}")
    print(f"Wrote {args.out_delta}")
    print(f"Wrote {args.out_md}")


if __name__ == "__main__":
    main()
