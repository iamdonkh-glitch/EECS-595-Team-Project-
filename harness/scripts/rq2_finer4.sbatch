#!/bin/bash
#SBATCH -J rq2-finer4
#SBATCH -c 4
#SBATCH --mem=48G
#SBATCH -t 08:00:00
# RQ2 finer direction 4: five samples per Adversarial item (AAAAB, BAAAA) at temperature 0.7 for one
# model, default probe, both splits; seeds 0-4, the card's other sampling settings kept. Same runner
# and settings as harness/scripts/run.sbatch, except sampling instead of --greedy (run.sbatch always
# passes --greedy). Submit from the harness folder. Env: MODEL. Optional: SEEDS (default "0 1 2 3 4").
set -euo pipefail
R=${CSE595_ROOT:-$HOME/cse595}
export CSE595_ROOT=$R CSE595_CODE=${CSE595_CODE:-${SLURM_SUBMIT_DIR:-$PWD}}
source "$CSE595_CODE/env.sh"
RUNS=${CSE595_RUNS:-$(dirname "$CSE595_CODE")/runs}/rq2
MODEL=${MODEL:?set MODEL}
SEEDS=${SEEDS:-0 1 2 3 4}
mkdir -p "$RUNS"
cd "$CSE595_CODE"
# temp files on node-local /tmp
export TMPDIR=/tmp/${USER}/rope_${SLURM_JOB_ID:-local}
mkdir -p "$TMPDIR"
trap 'rm -rf "$TMPDIR"' EXIT
nvidia-smi || true
# vLLM 0.11 parses CUDA_VISIBLE_DEVICES as integers; a MIG slice comes as a UUID and is index 0.
if [[ "${CUDA_VISIBLE_DEVICES:-}" == MIG-* ]]; then export CUDA_VISIBLE_DEVICES=0; fi
# Size vLLM to the card: <46000 MiB (A40 reports 45490) 0.85 / 12288;
# 46000-80000 MiB 0.90 / 16384; >=80000 MiB (RTX PRO 6000) 0.90 / 32768.
GPU_MIB=$(python -c "import torch; print(torch.cuda.get_device_properties(0).total_memory >> 20)")
if [ "${GPU_MIB:-0}" -lt 46000 ]; then
  export ROPE_GPU_MEM_UTIL=${ROPE_GPU_MEM_UTIL:-0.85}; export ROPE_MAX_MODEL_LEN=${ROPE_MAX_MODEL_LEN:-12288}
elif [ "${GPU_MIB:-0}" -lt 80000 ]; then
  export ROPE_GPU_MEM_UTIL=${ROPE_GPU_MEM_UTIL:-0.90}; export ROPE_MAX_MODEL_LEN=${ROPE_MAX_MODEL_LEN:-16384}
else
  export ROPE_GPU_MEM_UTIL=${ROPE_GPU_MEM_UTIL:-0.90}; export ROPE_MAX_MODEL_LEN=${ROPE_MAX_MODEL_LEN:-32768}
fi
echo "[run] gpu=$(python -c "import torch; print(torch.cuda.get_device_name(0))") mem_mib=$GPU_MIB util=$ROPE_GPU_MEM_UTIL max_model_len=$ROPE_MAX_MODEL_LEN"
echo "[finer4] code $(git rev-parse --short HEAD) model=$MODEL seeds=$SEEDS start=$(date -Is)"
for SEED in $SEEDS; do
  for SPLIT in validation train; do
    echo "[finer4] seed=$SEED split=$SPLIT start=$(date -Is)"
    python -m rope_runner.run --model "$MODEL" --probe default --split "$SPLIT" --subset AAAAB BAAAA \
      --temperature 0.7 --seed "$SEED" --chunk 128 --out "$RUNS/finer4_${MODEL}_${SPLIT}.jsonl" --resume
  done
done
echo "[finer4] done $(date -Is)"
