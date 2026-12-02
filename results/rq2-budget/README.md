# RQ2: thinking budget and think-answer consistency

Zhongqi Huang's runs and analyses for the thinking-budget sweep (Figure 2), think-answer consistency (Table 2) and finer directions 1–4. The sweep files are in each model's folder (`results/<model>/budget_*.jsonl`); the tables and the figure built from them are here. Every number below comes from these files and the RQ1 default files named under "Inputs".

**Status (2026-12-02).** The sweep, Figure 2, Table 2 (automatic reading) and finer directions 1–4 are final. One item is **MISSING**: the hand check of Table 2's reading rule (not done). See "Missing" at the end.

## What was run

The three models that reason (`mimo-sft-2508`, `mimo-rl-2508`, `qwen3vl-8b-thinking`), the official multi-object prompt (`default` probe), greedy decoding, on all Adversarial items (`AAAAB` and `BAAAA`, 502 images each order: Seen 168, Unseen 334) and, as a control where no inertia is possible, all 558 Heterogeneous items (Seen 312, Unseen 246; the plan named 500, and taking all of them avoids choosing which 58 to drop).

Each model and split ran at thinking budgets 0, 128, 512, 2048 and 8192 with truncate-and-close (`--budget N`): generation stops at N tokens, the harness appends Qwen3's early-stop sentence and `</think>`, and the model answers within 128 tokens. A trace that closes on its own before N is kept as is. Budget 0 closes the think block before any thinking token. 8192 is the RQ1 `max_tokens`, closed by force so that every call answers. The MiMo models also ran with `/no_think` (`--no-think`), the plan's check on budget 0.

| setting | value |
|---|---|
| code | branch `rq2/budget-sweep`, commit `0c56fcc` (adds budget 0, which `main` ran as "no budget"; see the commit message) |
| GPU | NVIDIA L40S, one per job (Lighthouse). The card reports 45,459 MiB, so `run.sbatch` used the A40 settings: `max_model_len` 12,288, GPU memory utilization 0.85 |
| vLLM / transformers / torch | 0.11.0 / 4.57.6 / 2.8.0 (`harness/requirements.txt`) |
| model revisions | as in `harness/README.md` |
| per call | `--greedy --chunk 128`, prefix caching `auto`, `answer_max_tokens` 128 |

Each job ran `harness/scripts/rq2_sweep.sbatch` (one model and split; each budget is one call of `harness/scripts/run.sbatch` with `PROBES=default SUBSETS="AAAAB BAAAA heterogenous" EXTRA="--chunk 128 --budget N"`):

| job | model | split | start (2026-12-01) | elapsed |
|---|---|---|---|---|
| 28285235 | qwen3vl-8b-thinking | Seen | 16:05 | 1:04:59 |
| 28285234 | qwen3vl-8b-thinking | Unseen | 16:05 | 1:20:13 |
| 28285237 | mimo-rl-2508 | Seen | 17:26 | 1:03:37 |
| 28285236 | mimo-rl-2508 | Unseen | 17:10 | 1:26:18 |
| 28285239 | mimo-sft-2508 | Seen | 18:37 | 0:42:20 |
| 28285238 | mimo-sft-2508 | Unseen | 18:30 | 0:56:58 |

**Integrity.** Each of the 34 files has one row per item (Seen 648, Unseen 914) and no duplicate keys. `image_path` and `model_path` are written relative to `$CSE595_ROOT`, as in the other results folders.

**Inputs from other branches** (the RQ1 reference and Table 2): `rq1_<model>_default_<split>.jsonl` and `rq1_<model>_adversarial_default_<split>.jsonl` of Qwen-Thinking (branch `rq1/qwen3vl-8b-thinking`, H100), MiMo-SFT (`rq1/mimo-sft-2508`, A40) and MiMo-RL (`rq2/forcing-results`, A40).

## Files

| file | contents | made by |
|---|---|---|
| `../<model>/budget_<model>_<split>_b<N>.jsonl` | sweep rows, one per item, for N in 0, 128, 512, 2048, 8192 | `harness/scripts/rq2_sweep.sbatch` |
| `../<model>/budget_<model>_<split>_nothink.jsonl` | MiMo with `/no_think` | same |
| `budget_tables.md`, `budget_table2.csv` | B accuracy, B = A and the control by budget, with CIs, thinking tokens used, forced and cut shares, uncut-only rates, and McNemar tests against 8192 | `analysis/budget_curve.py` |
| `budget_fig2.png`, `budget_fig2.pdf` | Figure 2 (also in `report/figures/`) | same |
| `think_answer_rq1.md` | Table 2 on the RQ1 Default runs | `analysis/think_answer.py` |
| `think_answer_b8192.md` | the same on the sweep's budget-8192 rows (all models on one GPU type, every call answered) | same |
| `hand_check_sample.csv` | the 150 items of the hand check (stratified by model and group, seed 0) | `analysis/think_answer.py --sample 150` |
| `trace_shape.md` | finer directions 1 (thinking length vs correctness) and 3 (box order, where B is read) | `analysis/trace_shape.py` |
| `cut_calls.md` | finer direction 2 (cut calls: loops, rerun of a sample) | `analysis/cut_calls.py` |
| `../<model>/finer2s_<model>_<split>.jsonl` | the rerun sample of finer direction 2 | `harness/scripts/rq2_finer2_sample.sbatch` |
| `../<model>/finer4_<model>_<split>.jsonl` | finer direction 4: five samples per Adversarial item at temperature 0.7 | `harness/scripts/rq2_finer4.sbatch` |
| `inertia_stability.md` | finer direction 4: are inertia errors stable across samples? | `analysis/inertia_stability.py` |

```bash
python analysis/budget_curve.py --out-dir results/rq2-budget results/*/budget_*.jsonl \
    --rq1 <RQ1 default and adversarial default files> > results/rq2-budget/budget_tables.md   # needs matplotlib
python analysis/think_answer.py --out-dir <dir> --sample 150 <RQ1 adversarial default files> > results/rq2-budget/think_answer_rq1.md
python analysis/think_answer.py results/*/budget_*_b8192.jsonl > results/rq2-budget/think_answer_b8192.md
python analysis/trace_shape.py <RQ1 default and adversarial default files> > results/rq2-budget/trace_shape.md
python analysis/cut_calls.py --rq1 <RQ1 default and adversarial default files> --rerun results/*/finer2s_*.jsonl > results/rq2-budget/cut_calls.md
python analysis/inertia_stability.py results/*/finer4_*.jsonl --rq1 <RQ1 adversarial default files> > results/rq2-budget/inertia_stability.md
```

## Results

**1. Thinking lowers inertia, and the first few hundred tokens do it.** B = A falls from budget 0 to 512 for every model and split, then stays flat (Figure 2). Budget 0 vs 8192 on the same B objects (exact McNemar, Holm over one model's comparisons):

| model | split | B = A at 0 | B = A at 8192 | diff | Holm p |
|---|---|---|---|---|---|
| MiMo-VL-7B-SFT | Seen | 28.3 | 25.0 | −3.3 | 1 |
| MiMo-VL-7B-SFT | Unseen | 41.0 | 34.0 | −7.0 | 7.2e-06 |
| MiMo-VL-7B-RL | Seen | 25.0 | 20.8 | −4.2 | 0.32 |
| MiMo-VL-7B-RL | Unseen | 42.1 | 33.2 | −8.8 | 1.0e-07 |
| Qwen3-VL-8B-Thinking | Seen | 31.0 | 24.7 | −6.2 | 0.034 |
| Qwen3-VL-8B-Thinking | Unseen | 37.3 | 35.9 | −1.3 | 1 |

Larger budgets change B = A little, although many traces run past 512 tokens (median thinking at budget 8192: MiMo-SFT 172–186, Qwen-Thinking 445–497, MiMo-RL 667–906): the gain comes within the first 512 tokens. The control moves less than B = A: Heterogeneous accuracy changes by −0.4 to +2.5 points from budget 0 to 8192. `/no_think` gives the same picture as budget 0 for MiMo: B = A from 3.6 points lower to 0.3 points higher.

**2. Under truncate-and-close MiMo-RL often keeps reasoning after the forced `</think>`.** Its 128-token answer is then cut (up to 11.7% of calls at budget 2048, Unseen), and the shared rule scores those objects wrong. The `uncut B` columns of `budget_tables.md` give the rates without them; the conclusions do not change. The dip of MiMo-RL's control at budget 2048 (Unseen) comes from these cut answers.

**3. Inertia is decided in the reasoning, not between reasoning and answer** (Table 2, automatic reading; not checked by hand, see Missing). The answer contradicts the trace's final reading of B in 0.2–0.4% of B objects (RQ1 runs; 0.3–0.5% at budget 8192). Of the 272–308 B objects answered with A, the trace's final reading is B in 1–3. Traces that change their reading of B move from B to A more often than from A to B (Qwen-Thinking 31 vs 11, MiMo-SFT 11 vs 6, MiMo-RL 33 vs 29).

**4. Short traces go with inertia (finer direction 1).** At the 8,192 cap, Qwen-Thinking's shortest fifth of traces (73–224 tokens) answers B with A in 68.1% of Adversarial items, against 16.1% for 309–488 tokens; MiMo-SFT 44.7% vs 23.1–33.6%, MiMo-RL 42.3% vs 21.9–29.0%. Harder items may also draw longer traces, so this is a correlation; the sweep is the manipulation.

**5. Most traces walk the boxes in order (finer direction 3).** The first mentions of boxes 1–5 come in order in 91–97% of MiMo-SFT and Qwen-Thinking traces and in 57–63% of MiMo-RL traces. In AAAAB, B is first read after all four A boxes in 78–96% of traces.

**6. Most cut calls are stuck in a loop (finer direction 2, `cut_calls.md`).** Of the 1,616 RQ1 Default calls cut at 8,192 tokens, the trace ends in a verbatim loop (the last 200 characters occur at least twice more in the 4,000 before them) in 48.3% (MiMo-RL), 72.9% (MiMo-SFT) and 74.1% (Qwen-Thinking); no trace that finished on its own after more than 2,000 tokens does. Adding tails that compress to under 16%, 67–88% of cut traces loop, against 2–7% of long finished ones.

A rerun confirms it. Rerunning all 1,616 cut calls with `--max-tokens 24576` was stopped after 40 minutes (jobs 28285263–28285265): the looping calls run to the new limit, and vLLM estimated 8–10 hours per model and split on an L40S. Instead, 20 random cut calls per model and split (120 in all; files `../<model>/finer2s_<model>_<split>.jsonl`, jobs 28285533–28285535, `harness/scripts/rq2_finer2_sample.sbatch`, `--chunk 8 --max-tokens 24576 --items-from <sampled keys>`, `max_model_len` 32,768, L40S) were rerun:

| model | n | ends before 8,192 | ends 8,192–24,576 | cut again (of which the RQ1 trace looped) |
|---|---|---|---|---|
| MiMo-VL-7B-SFT | 40 | 15 | 0 | 25 (23) |
| MiMo-VL-7B-RL | 40 | 12 | 1 | 27 (17) |
| Qwen3-VL-8B-Thinking | 40 | 13 | 0 | 27 (20) |

One call of 120 uses the extra tokens to finish. A rerun that ends before 8,192 tokens is a fresh greedy generation on another GPU type that took a different path, not a use of the extra tokens. So the Default deficit from cut calls in RQ1 is a looping failure, not a short limit.

**7. Inertia errors recur on the same items; they are not sampling noise (finer direction 4, `inertia_stability.md`).** Each Adversarial item was sampled 5 times with the default probe at temperature 0.7 (seeds 0–4; the model card's other settings: top_p 0.95, and top_k 20 for Qwen; `--temperature 0.7 --seed S --chunk 128`, `max_tokens` 8192 as in RQ1; files `../<model>/finer4_<model>_<split>.jsonl`). Jobs 28286389 (Qwen-Thinking, 3:07:52), 28286390 (MiMo-RL, 3:48:41) and 28286391 (MiMo-SFT, 2:22:07) ran `harness/scripts/rq2_finer4.sbatch` at commit `4064cb6` on one L40S each, 2026-12-01/02. Each file has 5 rows per item and no duplicate keys.

| model | B = A %, greedy RQ1 | B = A %, mean of 5 samples [CI] | repeat % [CI] | other order % [CI] | ICC | B = A in all 5 % | in none % | cut %, greedy / sampled |
|---|---|---|---|---|---|---|---|---|
| MiMo-VL-7B-SFT | 30.7 | 29.9 [26.7, 33.1] | 75.5 [72.3, 78.2] | 66.6 [62.0, 70.4] | 0.65 | 15.2 | 54.5 | 3.1 / 1.4 |
| MiMo-VL-7B-RL | 27.1 | 27.8 [24.5, 31.1] | 82.7 [79.9, 85.3] | 69.4 [64.6, 74.0] | 0.76 | 17.6 | 61.8 | 7.8 / 4.8 |
| Qwen3-VL-8B-Thinking | 29.7 | 31.5 [28.1, 35.1] | 83.6 [80.7, 86.1] | 77.5 [73.4, 81.0] | 0.76 | 21.4 | 57.5 | 9.3 / 0.8 |

*Repeat* is the probability that another sample of the same item labels B with A, given that one sample does. If inertia errors were independent draws at one rate for all items, it would equal the mean rate (27.8–31.5%); it is 75.5–83.6%. If the samples were independent at the mean rate, 0.2–0.3% of items would label B with A in all 5 samples; the observed share is 15.2–21.4%. Items that the greedy RQ1 run answered with A get A in 77.3–86.2% of their samples. Items it answered otherwise get A in 5.8–8.5% (section 4 of `inertia_stability.md`). *Other order* is the same probability for a sample of the same image in the other order (AAAAB vs BAAAA). At 66.6–77.5% it is a little below the same-order value, so which items err depends mostly on the image and its B object, less on B's position. The mean rates match greedy decoding, so the RQ1 numbers do not hinge on greedy decoding. Sampling also cuts fewer calls than greedy decoding, consistent with the loops of finding 6.

## Missing

- **MISSING: hand check of the trace-reading rule.** The plan reads 150 traces by hand and reports how often the automatic reading is right. Not done, so the rule is unvalidated. `hand_check_sample.csv` lists the planned 150-item sample (stratified by model and group, seed 0), and `analysis/hand_check_score.py` scores a hand-check export if one is made later. Indirect check only: the trace's final reading equals the answer for 93.8–97.8% of B objects where both exist (RQ1 runs; 92.6–97.0% at budget 8192; last column of `think_answer_*.md`). Answers usually repeat the trace, so this does not replace a hand check.
