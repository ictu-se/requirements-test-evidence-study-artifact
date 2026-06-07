#!/usr/bin/env bash
set -u

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1

mkdir -p logs results prompts

PACKS="prompts/strict_test_evidence_ablation_prompt_packs.jsonl"
RUN_ID="$(date +%Y%m%d_%H%M%S)"
LOG="logs/strict_overnight_ablation_${RUN_ID}.log"

log() {
  printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*" >> "$LOG"
}

model_slug() {
  printf '%s' "$1" | sed 's/:/_/g; s#/#_#g'
}

run_model() {
  local model="$1"
  local timeout_sec="$2"
  local slug
  slug="$(model_slug "$model")"
  local out="results/strict_ablation_outputs_${slug}.jsonl"
  local metrics="results/strict_ablation_metrics_${slug}.csv"
  local paired="results/strict_ablation_paired_${slug}.csv"
  local cond="results/strict_ablation_condition_summary_${slug}.csv"
  local delta="results/strict_ablation_delta_summary_${slug}.csv"
  local md="results/STRICT_ABLATION_SUMMARY_${slug}.md"

  if ! ollama list | awk '{print $1}' | grep -qx "$model"; then
    log "SKIP $model: model is not installed in Ollama."
    return 0
  fi

  log "START $model timeout=${timeout_sec}s output=$out"
  python3 scripts/run_local_model.py \
    --packs "$PACKS" \
    --model "$model" \
    --out "$out" \
    --timeout "$timeout_sec" \
    --resume >> "$LOG" 2>&1

  log "SCORE $model"
  python3 scripts/score_test_evidence_outputs.py "$out" \
    --packs "$PACKS" \
    --out "$metrics" \
    --paired-out "$paired" >> "$LOG" 2>&1

  log "SUMMARIZE $model"
  python3 scripts/summarize_condition_ablation.py "$metrics" \
    --out-condition "$cond" \
    --out-delta "$delta" \
    --out-md "$md" >> "$LOG" 2>&1

  log "DONE $model"
}

log "Preparing strict ablation prompt packs"
python3 scripts/prepare_strict_test_evidence_ablation_packs.py --out-packs "$PACKS" >> "$LOG" 2>&1

total_prompts="$(wc -l < "$PACKS" | tr -d ' ')"
log "Strict ablation prompts ready: ${total_prompts} rows"

run_model "qwen2.5-coder:7b" 240
run_model "deepseek-coder:6.7b" 240
run_model "qwen2.5-coder:14b" 360
run_model "qwen2.5-coder:32b" 480

log "All scheduled strict overnight ablations finished"
