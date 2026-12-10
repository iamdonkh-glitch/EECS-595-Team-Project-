#!/bin/bash
#SBATCH -J rq2-sweep
#SBATCH -c 4
#SBATCH --mem=48G
#SBATCH -t 08:00:00
# RQ2 thinking-budget sweep for one model and one split: the default probe on AAAAB, BAAAA and
# heterogenous, truncate-and-close at each budget in BUDGETS (one output file per budget), plus
# /no_think for the MiMo models (the budget-0 check in the plan). Each budget is one call of the
# team's harness/scripts/run.sbatch (greedy, --resume), run inside this allocation.
# Env: MODEL, SPLIT (train|validation). Optional: BUDGETS (default "0 128 512 2048 8192").
set -euo pipefail
R=${CSE595_ROOT:-$HOME/cse595}
export CSE595_ROOT=$R CSE595_CODE=${CSE595_CODE:-${SLURM_SUBMIT_DIR:-$PWD}}   # submit from the harness folder
RUNS=${CSE595_RUNS:-$(dirname "$CSE595_CODE")/runs}/rq2
MODEL=${MODEL:?set MODEL}
SPLIT=${SPLIT:?set SPLIT}
BUDGETS=${BUDGETS:-0 128 512 2048 8192}
mkdir -p "$RUNS"
cd "$CSE595_CODE"
echo "[sweep] code $(git rev-parse --short HEAD) model=$MODEL split=$SPLIT budgets=$BUDGETS start=$(date -Is)"
for B in $BUDGETS; do
  echo "[sweep] budget=$B start=$(date -Is)"
  MODEL=$MODEL SPLIT=$SPLIT PROBES=default SUBSETS="AAAAB BAAAA heterogenous" \
    EXTRA="--chunk 128 --budget $B" OUT=$RUNS/budget_${MODEL}_${SPLIT}_b${B}.jsonl \
    bash scripts/run.sbatch
done
if [[ $MODEL == mimo-* ]]; then
  echo "[sweep] no_think start=$(date -Is)"
  MODEL=$MODEL SPLIT=$SPLIT PROBES=default SUBSETS="AAAAB BAAAA heterogenous" \
    EXTRA="--chunk 128 --no-think" OUT=$RUNS/budget_${MODEL}_${SPLIT}_nothink.jsonl \
    bash scripts/run.sbatch
fi
echo "[sweep] done $(date -Is)"
