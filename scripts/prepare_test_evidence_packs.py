import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parent
ANNOTATIONS = ROOT / "datasets/11_from_source_code_to_user_goals__annotations/use_case_ground_truth_v1.csv"
REPOS = ROOT / "datasets/11_from_source_code_to_user_goals__candidate_repos"
RESULTS = PROJECT / "results"
PROMPTS = PROJECT / "prompts"

csv.field_size_limit(sys.maxsize)


def clean_row(row):
    return {key.lstrip("\ufeff"): value for key, value in row.items()}


def read_rows(path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return [clean_row(row) for row in csv.DictReader(handle)]


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys()) if rows else []
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def split_paths(value):
    if not value:
        return []
    return [
        item.strip().strip("`'\"")
        for item in re.split(r"\s*\|\s*", value)
        if item.strip()
    ]


def split_steps(value):
    if not value:
        return []
    return [item.strip() for item in re.split(r"\s*\|\s*", value) if item.strip()]


def read_text(path, limit):
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""
    text = text.strip()
    return text if len(text) <= limit else text[:limit] + "\n...[truncated]..."


def test_names(text):
    names = []
    patterns = [
        r"\bdef\s+(test_[A-Za-z0-9_]+)\s*\(",
        r"\b(?:public\s+)?void\s+([A-Za-z0-9_]*[Tt]est[A-Za-z0-9_]*)\s*\(",
        r"\b(?:it|test)\s*\(\s*['\"]([^'\"]+)['\"]",
        r"\bfunction\s+(test[A-Za-z0-9_]+)\s*\(",
    ]
    for pattern in patterns:
        names.extend(re.findall(pattern, text))
    return list(dict.fromkeys(names))


def path_exists(repo_dir, rel_path):
    path = repo_dir / rel_path
    if path.exists():
        return path
    # Some annotations use paths relative to a nested module. Try suffix match.
    matches = [p for p in repo_dir.rglob(Path(rel_path).name) if rel_path.replace("\\", "/").endswith(p.name)]
    for candidate in matches:
        if candidate.is_file() and candidate.as_posix().endswith(rel_path.replace("\\", "/")):
            return candidate
    return path


def test_snippets(repo_dir, paths, per_file_chars=2200, total_chars=7000):
    blocks = []
    used = 0
    for rel in paths:
        path = path_exists(repo_dir, rel)
        text = read_text(path, per_file_chars) if path.exists() else ""
        if not text:
            continue
        names = test_names(text)
        header = f"### {rel}"
        if names:
            header += "\nTest names: " + ", ".join(names[:12])
        block = f"{header}\n{text}"
        if used + len(block) > total_chars:
            remaining = total_chars - used
            if remaining < 500:
                break
            block = block[:remaining] + "\n...[truncated]..."
        blocks.append(block)
        used += len(block)
        if used >= total_chars:
            break
    return "\n\n".join(blocks)


def prompt_for(row, condition, snippets):
    main_flow = split_steps(row["main_flow"])
    payload = {
        "task": (
            "Recover the user-visible use case from the given software evidence. "
            "Return only JSON with keys: actor, use_case_name, description, main_flow, "
            "behavior_claims, evidence_paths, test_path_mentions, unsupported_behavior_warnings."
        ),
        "condition": condition,
        "repository": row["repository_folder"],
        "known_actor_hint": row["actor"],
        "known_use_case_name_hint": row["use_case_name"],
        "description_hint": row["description"],
        "main_flow_hint": main_flow,
        "code_paths": split_paths(row["code_paths"]),
        "api_paths": split_paths(row["api_paths"]),
    }
    if condition == "with_tests":
        payload["test_paths"] = split_paths(row["test_paths"])
        payload["test_evidence"] = snippets
    else:
        payload["test_paths"] = []
        payload["test_evidence"] = ""
    return json.dumps(payload, ensure_ascii=False, indent=2)


def stable_task_id(row, index):
    slug = re.sub(r"[^a-z0-9]+", "-", f"{row['repository_folder']} {row['use_case_name']}".lower()).strip("-")
    return f"uc{index:03d}-{slug[:80]}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--annotations", default=str(ANNOTATIONS))
    parser.add_argument("--repos-dir", default=str(REPOS))
    parser.add_argument("--out-inventory", default=str(RESULTS / "test_evidence_inventory.csv"))
    parser.add_argument("--out-packs", default=str(PROMPTS / "with_without_test_prompt_packs.jsonl"))
    parser.add_argument("--max-cases", type=int, default=0, help="optional cap for smoke runs")
    args = parser.parse_args()

    annotations = Path(args.annotations)
    repos_dir = Path(args.repos_dir)
    rows = [row for row in read_rows(annotations) if row.get("test_paths", "").strip()]
    if args.max_cases:
        rows = rows[: args.max_cases]

    inventory = []
    packs = []
    for index, row in enumerate(rows, start=1):
        repo_dir = repos_dir / row["repository_folder"]
        paths = split_paths(row["test_paths"])
        resolved = [path_exists(repo_dir, path) for path in paths]
        existing = [path for path in resolved if path.exists()]
        snippets = test_snippets(repo_dir, paths)
        names = []
        for path in existing:
            names.extend(test_names(read_text(path, 4000)))
        names = list(dict.fromkeys(names))
        task_id = stable_task_id(row, index)
        inventory.append({
            "task_id": task_id,
            "project": row["project"],
            "repository_folder": row["repository_folder"],
            "actor": row["actor"],
            "use_case_name": row["use_case_name"],
            "test_path_count": len(paths),
            "existing_test_path_count": len(existing),
            "missing_test_path_count": len(paths) - len(existing),
            "test_name_count": len(names),
            "snippet_chars": len(snippets),
            "code_path_count": len(split_paths(row["code_paths"])),
            "api_path_count": len(split_paths(row["api_paths"])),
            "review_status": row.get("review_status", ""),
            "test_paths": " | ".join(paths),
            "test_names": " | ".join(names[:30]),
        })
        for condition in ["without_tests", "with_tests"]:
            packs.append({
                "task_id": task_id,
                "condition": condition,
                "project": row["project"],
                "repository_folder": row["repository_folder"],
                "actor": row["actor"],
                "use_case_name": row["use_case_name"],
                "description": row["description"],
                "main_flow": split_steps(row["main_flow"]),
                "code_paths": split_paths(row["code_paths"]),
                "api_paths": split_paths(row["api_paths"]),
                "test_paths": paths,
                "prompt": prompt_for(row, condition, snippets),
            })

    write_csv(Path(args.out_inventory), inventory)
    write_jsonl(Path(args.out_packs), packs)
    by_repo = Counter(row["repository_folder"] for row in rows)
    print(f"Prepared {len(rows)} use cases with test evidence")
    print(f"Wrote inventory to {args.out_inventory}")
    print(f"Wrote prompt packs to {args.out_packs}")
    print("Top repositories:", by_repo.most_common(8))


if __name__ == "__main__":
    main()
