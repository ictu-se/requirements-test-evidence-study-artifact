import argparse
import json
import re
import socket
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path


PROJECT = Path(__file__).resolve().parents[1]
PROMPTS = PROJECT / "prompts"
RESULTS = PROJECT / "results"


SYSTEM_PROMPT = (
    "You are evaluating software requirements evidence. "
    "Return strict JSON only. Do not include markdown."
)


def load_jsonl(path):
    with Path(path).open("r", encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def append_jsonl(path, row):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def run_ollama_api(model, prompt, timeout, host):
    full_prompt = SYSTEM_PROMPT + "\n\n" + prompt
    payload = json.dumps({
        "model": model,
        "prompt": full_prompt,
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0,
        },
    }).encode("utf-8")
    started = time.time()
    request = urllib.request.Request(
        host.rstrip("/") + "/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        body = json.loads(response.read().decode("utf-8"))
    return {
        "stdout": clean_terminal_text(body.get("response", "")),
        "stderr": "",
        "returncode": 0,
        "elapsed_sec": time.time() - started,
    }


def run_ollama_cli(model, prompt, timeout):
    full_prompt = SYSTEM_PROMPT + "\n\n" + prompt
    started = time.time()
    proc = subprocess.run(
        ["ollama", "run", model],
        input=full_prompt,
        text=True,
        capture_output=True,
        timeout=timeout,
    )
    return {
        "stdout": clean_terminal_text(proc.stdout),
        "stderr": clean_terminal_text(proc.stderr),
        "returncode": proc.returncode,
        "elapsed_sec": time.time() - started,
    }


def clean_terminal_text(text):
    text = text or ""
    text = re.sub(r"\x1b\[[0-?]*[ -/]*[@-~]", "", text)
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", text)
    return text.strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--packs", default=str(PROMPTS / "with_without_test_prompt_packs.jsonl"))
    parser.add_argument("--model", default="qwen2.5-coder:1.5b")
    parser.add_argument("--out", default=None)
    parser.add_argument("--max-tasks", type=int, default=0)
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--ollama-host", default="http://127.0.0.1:11434")
    parser.add_argument("--fallback-cli", action="store_true")
    args = parser.parse_args()

    packs = load_jsonl(args.packs)
    if args.max_tasks:
        task_ids = []
        selected = []
        for row in packs:
            if row["task_id"] not in task_ids:
                task_ids.append(row["task_id"])
            if len(task_ids) <= args.max_tasks:
                selected.append(row)
        packs = selected

    out_path = Path(args.out) if args.out else RESULTS / f"with_without_test_outputs_{args.model.replace(':', '_').replace('/', '_')}.jsonl"
    completed = set()
    if args.resume and out_path.exists():
        for row in load_jsonl(out_path):
            completed.add((row["task_id"], row["condition"], row.get("model", "")))

    for index, pack in enumerate(packs, start=1):
        key = (pack["task_id"], pack["condition"], args.model)
        if key in completed:
            continue
        percent = index * 100 / len(packs)
        print(f"[{index}/{len(packs)} | {percent:6.2f}%] {pack['condition']} {pack['task_id']}", flush=True)
        try:
            try:
                result = run_ollama_api(args.model, pack["prompt"], args.timeout, args.ollama_host)
            except (urllib.error.URLError, TimeoutError, socket.timeout, json.JSONDecodeError) as api_error:
                if not args.fallback_cli:
                    result = {
                        "stdout": "",
                        "stderr": f"api_error: {api_error}",
                        "returncode": -1,
                        "elapsed_sec": args.timeout,
                    }
                else:
                    result = run_ollama_cli(args.model, pack["prompt"], args.timeout)
                    result["stderr"] = (result.get("stderr", "") + f"\nAPI fallback reason: {api_error}").strip()
        except subprocess.TimeoutExpired as exc:
            result = {
                "stdout": exc.stdout or "",
                "stderr": f"timeout after {args.timeout}s",
                "returncode": -1,
                "elapsed_sec": args.timeout,
            }
        append_jsonl(out_path, {
            "task_id": pack["task_id"],
            "condition": pack["condition"],
            "model": args.model,
            **result,
        })
    print(f"Wrote outputs to {out_path}")


if __name__ == "__main__":
    main()
