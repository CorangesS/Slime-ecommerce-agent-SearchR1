#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
SLIME_ROOT="$REPO_ROOT/third_party/slime"

source "$SLIME_ROOT/scripts/models/qwen2.5-3B.sh"

CKPT_ARGS=(
  --hf-checkpoint /root/Qwen2.5-3B/
  --ref-load /root/Qwen2.5-3B_torch_dist/
)

ROLLOUT_ARGS=(
  --prompt-data "$REPO_ROOT/data/train.jsonl"
  --input-key prompt
  --label-key label
  --metadata-key metadata
  --apply-chat-template
  --rollout-shuffle
  --num-rollout 4
  --rollout-batch-size 2
  --n-samples-per-prompt 1
  --rollout-max-response-len 256
  --rollout-temperature 0.2
)

GRPO_ARGS=(
  --advantage-estimator grpo
  --use-kl-loss
  --kl-loss-coef 0.001
  --kl-loss-type low_var_kl
)

PERF_ARGS=(
  --tensor-model-parallel-size 1
  --pipeline-model-parallel-size 1
  --sequence-parallel
  --use-dynamic-batch-size
  --max-tokens-per-gpu 4096
)

CUSTOM_ARGS=(
  --custom-generate-function-path ecommerce_agent_r1.generate.generate
  --custom-rm-path ecommerce_agent_r1.reward.reward_func
)

export PYTHONUNBUFFERED=1
export PYTHONPATH="$REPO_ROOT:$SLIME_ROOT${PYTHONPATH:+:$PYTHONPATH}"

cd "$SLIME_ROOT"
python3 train.py \
  --actor-num-nodes 1 \
  --actor-num-gpus-per-node 1 \
  --rollout-num-gpus 1 \
  --colocate \
  "${MODEL_ARGS[@]}" \
  "${CKPT_ARGS[@]}" \
  "${ROLLOUT_ARGS[@]}" \
  "${GRPO_ARGS[@]}" \
  "${PERF_ARGS[@]}" \
  "${CUSTOM_ARGS[@]}"
