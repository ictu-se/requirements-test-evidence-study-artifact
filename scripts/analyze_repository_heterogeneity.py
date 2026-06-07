import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
RESULTS = PROJECT / "results"
csv.field_size_limit(sys.maxsize)


METRICS = [
    "behavior_coverage",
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


def per_model_repo(rows, baseline):
    by_key = defaultdict(dict)
    for row in rows:
        by_key[(row["task_id"], row["repository_folder"])][row["condition"]] = row
    out = []
    for condition in sorted({row["condition"] for row in rows if row["condition"] != baseline}):
        repo_values = defaultdict(lambda: defaultdict(list))
        for (task_id, repo), grouped in by_key.items():
            if baseline not in grouped or condition not in grouped:
                continue
            for metric in METRICS:
                repo_values[repo][metric].append(float(grouped[condition][metric]) - float(grouped[baseline][metric]))
        for repo, metric_values in repo_values.items():
            row = {
                "model": rows[0]["model"],
                "repository_folder": repo,
                "condition": condition,
                "n": len(next(iter(metric_values.values()))),
            }
            for metric, values in metric_values.items():
                row[f"mean_delta_{metric}"] = f(sum(values) / len(values))
                row[f"positive_{metric}"] = sum(v > 0 for v in values)
                row[f"negative_{metric}"] = sum(v < 0 for v in values)
            out.append(row)
    return out


def aggregate(rows):
    grouped = defaultdict(lambda: defaultdict(list))
    for row in rows:
        key = (row["repository_folder"], row["condition"])
        for metric in METRICS:
            grouped[key][metric].append(float(row[f"mean_delta_{metric}"]))
    out = []
    for (repo, condition), metric_values in sorted(grouped.items()):
        row = {
            "repository_folder": repo,
            "condition": condition,
            "models": len(next(iter(metric_values.values()))),
        }
        for metric, values in metric_values.items():
            row[f"cross_model_mean_delta_{metric}"] = f(sum(values) / len(values))
            row[f"models_positive_{metric}"] = sum(v > 0 for v in values)
            row[f"models_negative_{metric}"] = sum(v < 0 for v in values)
        out.append(row)
    return out


def write_markdown(path, rows):
    focus = [row for row in rows if row["condition"] == "test_paths_only"]
    focus = sorted(focus, key=lambda r: float(r["cross_model_mean_delta_composite_score"]), reverse=True)
    lines = [
        "# Repository-Level Heterogeneity",
        "",
        "This table aggregates strict-run deltas for `test_paths_only` against `without_tests` across the four larger models. Positive composite deltas indicate repositories where explicit test paths most improved the trace-oriented score.",
        "",
        "| Repository | Models | Delta composite | Delta behavior | Delta test-path accuracy | Delta unsupported | Delta missing-flow |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in focus:
        lines.append(
            f"| `{row['repository_folder']}` | {row['models']} | "
            f"{row['cross_model_mean_delta_composite_score']} | "
            f"{row['cross_model_mean_delta_behavior_coverage']} | "
            f"{row['cross_model_mean_delta_test_path_mention_accuracy']} | "
            f"{row['cross_model_mean_delta_unsupported_behavior_rate']} | "
            f"{row['cross_model_mean_delta_missing_flow_step_rate']} |"
        )
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--glob", default="strict_ablation_metrics_*.csv")
    parser.add_argument("--results-dir", default=str(RESULTS))
    parser.add_argument("--baseline", default="without_tests")
    parser.add_argument("--out-model-repo", default=str(RESULTS / "strict_repository_heterogeneity_by_model.csv"))
    parser.add_argument("--out-aggregate", default=str(RESULTS / "strict_repository_heterogeneity_cross_model.csv"))
    parser.add_argument("--out-md", default=str(RESULTS / "STRICT_REPOSITORY_HETEROGENEITY.md"))
    args = parser.parse_args()

    model_repo = []
    for path in sorted(Path(args.results_dir).glob(args.glob)):
        model_repo.extend(per_model_repo(read_csv(path), args.baseline))
    aggregate_rows = aggregate(model_repo)
    write_csv(Path(args.out_model_repo), model_repo)
    write_csv(Path(args.out_aggregate), aggregate_rows)
    write_markdown(Path(args.out_md), aggregate_rows)
    print(f"Wrote {args.out_model_repo}")
    print(f"Wrote {args.out_aggregate}")
    print(f"Wrote {args.out_md}")


if __name__ == "__main__":
    main()
