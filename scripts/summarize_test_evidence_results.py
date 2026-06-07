import argparse
import csv
import statistics
from collections import Counter, defaultdict
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "results"


METRICS = [
    "parse_ok",
    "behavior_coverage",
    "path_fidelity",
    "test_path_mention_accuracy",
    "unsupported_behavior_rate",
    "missing_flow_step_rate",
    "composite_score",
]

DELTA_METRICS = [
    "delta_behavior_coverage",
    "delta_path_fidelity",
    "delta_test_path_mention_accuracy",
    "delta_unsupported_behavior_rate",
    "delta_missing_flow_step_rate",
    "delta_composite_score",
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


def f(value):
    return f"{value:.4f}"


def describe_direction(metric, value):
    if abs(value) < 0.00005:
        return f"{metric} is effectively unchanged"
    direction = "increases" if value > 0 else "decreases"
    return f"{metric} {direction} by {f(abs(value))}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--metrics", default=str(RESULTS / "test_evidence_impact_metrics_qwen2.5-coder_1.5b_full.csv"))
    parser.add_argument("--pairs", default=str(RESULTS / "test_evidence_paired_deltas_qwen2.5-coder_1.5b_full.csv"))
    parser.add_argument("--out-condition", default=str(RESULTS / "condition_summary_qwen2.5-coder_1.5b_full.csv"))
    parser.add_argument("--out-deltas", default=str(RESULTS / "paired_delta_summary_qwen2.5-coder_1.5b_full.csv"))
    parser.add_argument("--out-md", default=str(RESULTS / "TEST_EVIDENCE_IMPACT_SUMMARY.md"))
    parser.add_argument("--model", default="qwen2.5-coder:1.5b")
    args = parser.parse_args()

    rows = read_csv(args.metrics)
    pairs = read_csv(args.pairs)
    by_condition = defaultdict(list)
    for row in rows:
        by_condition[row["condition"]].append(row)

    condition_rows = []
    for condition in ["without_tests", "with_tests"]:
        condition_rows.append({
            "condition": condition,
            "n": len(by_condition[condition]),
            **{
                f"mean_{metric}": f(sum(float(row[metric]) for row in by_condition[condition]) / len(by_condition[condition]))
                for metric in METRICS
            },
        })
    write_csv(Path(args.out_condition), condition_rows)

    delta_rows = []
    for metric in DELTA_METRICS:
        values = [float(row[metric]) for row in pairs]
        delta_rows.append({
            "metric": metric,
            "n": len(values),
            "mean": f(sum(values) / len(values)),
            "median": f(statistics.median(values)),
            "positive": sum(value > 0 for value in values),
            "negative": sum(value < 0 for value in values),
            "zero": sum(value == 0 for value in values),
        })
    write_csv(Path(args.out_deltas), delta_rows)

    parse_counts = Counter((row["condition"], row["parse_ok"]) for row in rows)
    lines = [
        "# Test Evidence Impact Summary",
        "",
        f"Model: `{args.model}`.",
        "",
        f"- Output rows: {len(rows)}",
        f"- Paired use cases: {len(pairs)}",
        f"- Parse OK without tests: {parse_counts[('without_tests', '1')]}/{len(by_condition['without_tests'])}",
        f"- Parse OK with tests: {parse_counts[('with_tests', '1')]}/{len(by_condition['with_tests'])}",
        "",
        "## Condition Means",
        "",
        "| Condition | Behavior coverage | Path fidelity | Test-path mention accuracy | Unsupported behavior rate | Missing flow-step rate | Composite |",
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
        "## Paired Deltas",
        "",
        "Positive means the `with_tests` condition is larger than `without_tests`.",
        "",
        "| Metric | Mean delta | Median delta | Positive | Negative | Zero |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for row in delta_rows:
        lines.append(
            f"| {row['metric']} | {row['mean']} | {row['median']} | "
            f"{row['positive']} | {row['negative']} | {row['zero']} |"
        )
    delta_by_metric = {row["metric"]: float(row["mean"]) for row in delta_rows}
    lines.extend([
        "",
        "## Initial Interpretation",
        "",
        "Adding test evidence strongly improves whether the model mentions the relevant test paths. "
        "The paired composite score also improves for most use cases. However, the same evidence does "
        "not uniformly improve behavioral recovery: "
        f"{describe_direction('mean behavior coverage', delta_by_metric['delta_behavior_coverage'])}, "
        f"{describe_direction('mean missing flow-step rate', delta_by_metric['delta_missing_flow_step_rate'])}, "
        f"and {describe_direction('mean unsupported behavior rate', delta_by_metric['delta_unsupported_behavior_rate'])}. "
        "The first empirical claim should therefore be framed as an evidence-routing effect rather than a universal quality gain.",
    ])
    Path(args.out_md).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {args.out_condition}")
    print(f"Wrote {args.out_deltas}")
    print(f"Wrote {args.out_md}")


if __name__ == "__main__":
    main()
