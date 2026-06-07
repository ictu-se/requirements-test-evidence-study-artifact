import argparse
import csv
import math
import random
import statistics
import sys
from collections import defaultdict
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "results"
csv.field_size_limit(sys.maxsize)


METRICS = [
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
    fields = list(rows[0].keys()) if rows else []
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def f(value):
    return f"{value:.4f}"


def binom_tail(n, k):
    if n == 0:
        return 1.0
    observed = min(k, n - k)
    prob = sum(math.comb(n, i) for i in range(observed + 1)) / (2 ** n)
    return min(1.0, 2 * prob)


def bootstrap_ci(values, iterations=5000, seed=7):
    if not values:
        return 0.0, 0.0
    rng = random.Random(seed)
    means = []
    n = len(values)
    for _ in range(iterations):
        sample = [values[rng.randrange(n)] for _ in range(n)]
        means.append(sum(sample) / n)
    means.sort()
    return means[int(0.025 * iterations)], means[int(0.975 * iterations)]


def paired_rows(rows, baseline):
    by_task = defaultdict(dict)
    for row in rows:
        by_task[row["task_id"]][row["condition"]] = row
    conditions = sorted({row["condition"] for row in rows if row["condition"] != baseline})
    for condition in conditions:
        pairs = [
            (task_id, grouped[baseline], grouped[condition])
            for task_id, grouped in by_task.items()
            if baseline in grouped and condition in grouped
        ]
        yield condition, pairs


def summarize_file(path, baseline):
    rows = read_csv(path)
    model = rows[0]["model"] if rows else path.stem
    summary = []
    for condition, pairs in paired_rows(rows, baseline):
        for metric in METRICS:
            values = [float(test[metric]) - float(base[metric]) for _, base, test in pairs]
            nonzero = [v for v in values if v != 0]
            positive = sum(v > 0 for v in values)
            negative = sum(v < 0 for v in values)
            ci_low, ci_high = bootstrap_ci(values)
            summary.append({
                "model": model,
                "condition": condition,
                "baseline": baseline,
                "metric": metric,
                "n": len(values),
                "mean_delta": f(sum(values) / len(values)),
                "median_delta": f(statistics.median(values)),
                "ci95_low": f(ci_low),
                "ci95_high": f(ci_high),
                "positive": positive,
                "negative": negative,
                "zero": sum(v == 0 for v in values),
                "sign_test_p": f(binom_tail(len(nonzero), sum(v > 0 for v in nonzero))),
            })
    return summary


def write_markdown(path, rows):
    focus = [
        row for row in rows
        if row["metric"] in {"composite_score", "behavior_coverage", "test_path_mention_accuracy", "unsupported_behavior_rate"}
        and row["condition"] in {"test_paths_only", "full_tests", "test_snippets_only"}
    ]
    lines = [
        "# Strict Paired Statistical Summary",
        "",
        "Deltas are computed against `without_tests` within the same use case. Confidence intervals are paired bootstrap 95% intervals over use cases. The sign-test p-value is a two-sided exact sign test over nonzero paired deltas.",
        "",
        "| Model | Condition | Metric | Mean delta | 95% CI | Positive | Negative | Zero | Sign p |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in focus:
        lines.append(
            f"| `{row['model']}` | `{row['condition']}` | {row['metric']} | "
            f"{row['mean_delta']} | [{row['ci95_low']}, {row['ci95_high']}] | "
            f"{row['positive']} | {row['negative']} | {row['zero']} | {row['sign_test_p']} |"
        )
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--glob", default="strict_ablation_metrics_*.csv")
    parser.add_argument("--results-dir", default=str(RESULTS))
    parser.add_argument("--baseline", default="without_tests")
    parser.add_argument("--out", default=str(RESULTS / "strict_paired_statistical_tests.csv"))
    parser.add_argument("--out-md", default=str(RESULTS / "STRICT_PAIRED_STATISTICAL_TESTS.md"))
    args = parser.parse_args()

    all_rows = []
    for path in sorted(Path(args.results_dir).glob(args.glob)):
        all_rows.extend(summarize_file(path, args.baseline))
    write_csv(Path(args.out), all_rows)
    write_markdown(Path(args.out_md), all_rows)
    print(f"Wrote {args.out}")
    print(f"Wrote {args.out_md}")


if __name__ == "__main__":
    main()
