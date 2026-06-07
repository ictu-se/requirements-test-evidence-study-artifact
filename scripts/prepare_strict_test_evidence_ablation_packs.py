import argparse
import csv
import json
import re
import sys
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
ROOT = PROJECT.parent
ANNOTATIONS = ROOT / "datasets/11_from_source_code_to_user_goals__annotations/use_case_ground_truth_v1.csv"
REPOS = ROOT / "datasets/11_from_source_code_to_user_goals__candidate_repos"
PROMPTS = PROJECT / "prompts"
csv.field_size_limit(sys.maxsize)


def clean_row(row):
    return {key.lstrip("\ufeff"): value for key, value in row.items()}


def read_rows(path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return [clean_row(row) for row in csv.DictReader(handle)]


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def split_paths(value):
    if not value:
        return []
    return [item.strip().strip("`'\"") for item in re.split(r"\s*\|\s*", value) if item.strip()]


def split_steps(value):
    if not value:
        return []
    return [item.strip() for item in re.split(r"\s*\|\s*", value) if item.strip()]


def stable_task_id(row, index):
    slug = re.sub(r"[^a-z0-9]+", "-", f"{row['repository_folder']} {row['use_case_name']}".lower()).strip("-")
    return f"uc{index:03d}-{slug[:80]}"


def path_exists(repo_dir, rel_path):
    path = repo_dir / rel_path
    if path.exists():
        return path
    matches = [p for p in repo_dir.rglob(Path(rel_path).name) if rel_path.replace("\\", "/").endswith(p.name)]
    for candidate in matches:
        if candidate.is_file() and candidate.as_posix().endswith(rel_path.replace("\\", "/")):
            return candidate
    return path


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


def evidence_blocks(repo_dir, paths, per_file_chars, total_chars, include_test_names=False):
    blocks = []
    names = []
    used = 0
    for rel in paths:
        path = path_exists(repo_dir, rel)
        text = read_text(path, per_file_chars) if path.exists() else ""
        if not text:
            continue
        found_names = test_names(text)
        names.extend(found_names)
        header = f"### {rel}"
        if include_test_names and found_names:
            header += "\nTest names: " + ", ".join(found_names[:12])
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
    return list(dict.fromkeys(names)), "\n\n".join(blocks)


def prompt_for(row, condition, code_snippets, test_paths, test_names_value, test_snippets):
    payload = {
        "task": (
            "Recover the user-visible use case from software artifacts. "
            "Do not assume hidden requirements. Use only the provided code/API/test evidence. "
            "Return strict JSON only with keys: actor, use_case_name, description, main_flow, "
            "behavior_claims, evidence_paths, test_path_mentions, unsupported_behavior_warnings."
        ),
        "condition": condition,
        "repository": row["repository_folder"],
        "code_paths": split_paths(row["code_paths"]),
        "api_paths": split_paths(row["api_paths"]),
        "code_evidence": code_snippets,
        "test_paths": [],
        "test_names": [],
        "test_evidence": "",
    }
    if condition in {"test_paths_only", "full_tests"}:
        payload["test_paths"] = test_paths
    if condition in {"test_names_only", "full_tests"}:
        payload["test_names"] = test_names_value
    if condition in {"test_snippets_only", "full_tests"}:
        payload["test_evidence"] = test_snippets
    return json.dumps(payload, ensure_ascii=False, indent=2)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--annotations", default=str(ANNOTATIONS))
    parser.add_argument("--repos-dir", default=str(REPOS))
    parser.add_argument("--out-packs", default=str(PROMPTS / "strict_test_evidence_ablation_prompt_packs.jsonl"))
    parser.add_argument("--max-cases", type=int, default=0)
    args = parser.parse_args()

    rows = [row for row in read_rows(Path(args.annotations)) if row.get("test_paths", "").strip()]
    if args.max_cases:
        rows = rows[: args.max_cases]

    conditions = [
        "without_tests",
        "test_paths_only",
        "test_names_only",
        "test_snippets_only",
        "full_tests",
    ]
    packs = []
    for index, row in enumerate(rows, start=1):
        repo_dir = Path(args.repos_dir) / row["repository_folder"]
        task_id = stable_task_id(row, index)
        test_paths_value = split_paths(row["test_paths"])
        code_paths = split_paths(row["code_paths"]) + split_paths(row["api_paths"])
        _, code_snippets = evidence_blocks(repo_dir, code_paths, per_file_chars=1800, total_chars=7200)
        test_names_value, test_snippets = evidence_blocks(
            repo_dir,
            test_paths_value,
            per_file_chars=1600,
            total_chars=5200,
            include_test_names=True,
        )
        for condition in conditions:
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
                "test_paths": test_paths_value,
                "prompt": prompt_for(row, condition, code_snippets, test_paths_value, test_names_value, test_snippets),
            })
    write_jsonl(Path(args.out_packs), packs)
    print(f"Wrote {len(packs)} strict ablation prompt rows to {args.out_packs}")


if __name__ == "__main__":
    main()
