#!/bin/bash
#SBATCH -J rq2-finer2s
#SBATCH -c 4
#SBATCH --mem=48G
#SBATCH -t 04:00:00
# RQ2 finer direction 2 (sample): redo 20 random cut default-probe calls per split of one model's RQ1 run (cut at
# 8,192 tokens, with --max-tokens 24576 (3x), greedy, all five subsets, both splits. Each split is
# one call of the team's harness/scripts/run.sbatch inside this allocation.
# Env: MODEL. Key lists: runs/rq2/finer2_keys/<model>_<split>.txt (the cut rows' keys).
set -euo pipefail
R=${CSE595_ROOT:-$HOME/cse595}
export CSE595_ROOT=$R CSE595_CODE=${CSE595_CODE:-${SLURM_SUBMIT_DIR:-$PWD}}   # submit from the harness folder
export ROPE_MAX_MODEL_LEN=32768      # room for ~2,400 prompt tokens + 24,576 new ones
RUNS=${CSE595_RUNS:-$(dirname "$CSE595_CODE")/runs}/rq2
MODEL=${MODEL:?set MODEL}
cd "$CSE595_CODE"
echo "[finer2] code $(git rev-parse --short HEAD) model=$MODEL start=$(date -Is)"
for SPLIT in validation train; do
  echo "[finer2] split=$SPLIT start=$(date -Is)"
  MODEL=$MODEL SPLIT=$SPLIT PROBES=default \
    EXTRA="--chunk 8 --max-tokens 24576 --items-from $RUNS/finer2_keys/sample_${MODEL}_${SPLIT}.txt" \
    OUT=$RUNS/finer2s_${MODEL}_${SPLIT}.jsonl bash scripts/run.sbatch
done
echo "[finer2] done $(date -Is)"
