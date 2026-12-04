# RQ3 Table 3: error taxonomy of the RQ1 runs

Every scored object of the four RQ1 runs (MiMo-VL-7B SFT-2508 and RL-2508, Qwen3-VL-8B Instruct and Thinking; `default` and `single`; all 5,163 ROPE items) gets one category: correct, or one of seven error types. Table 3 gives the share of each category per model x subset x probe x split, for the tolerant parse (primary) and the strict (moh) parse.

This folder holds analysis output only. No model was run for it.

| file | contents | made by |
|---|---|---|
| `rq3_tables.md` | (a) Table 3, tolerant; (b) Table 3, strict; (c) the odd box B on Adversarial; (d) composition of the errors; (e) checks | `analysis/rq3_table3.py` |
| `rq3_table3.csv` | category counts, one line per model x subset x probe x split x parser (160 lines) | `analysis/rq3_table3.py` |
| `rq3_paired.md`, `rq3_paired.csv` | paired tests of each error category: reasoning vs non-reasoning version, and single vs default (section "Paired tests") | `analysis/rq3_paired.py` |
| `rq3_figure3.png` | Figure 3: accuracy by box size, area rank, distance from the image centre and class frequency | `analysis/rq3_figure3.py` |
| `rq3_figure3_finer.png` | finer directions 1-3: B=A by A-B class similarity, B-A box gap, B's single-object correctness and B size | `analysis/rq3_figure3.py` |
| `rq3_figure3.md`, `rq3_regression.csv` | grouped logistic regressions behind Figure 3, tolerant and (as a robustness check) strict parse; every coefficient in the CSV, with a `parser` column | `analysis/rq3_figure3.py` |
| `rq3_covariates.csv` | the covariates of every object (25,815 lines; model-independent) | `analysis/rq3_figure3.py` |
| `class_frequency.csv` | training-set frequency of each candidate class (COCO 2017 train; ADE20K from the full ADE20K index) | `analysis/rq3_class_frequency.py`, then `analysis/rq3_ade_frequency.py` for the ADE rows |
| `hand_check_sample.jsonl` | the 100 errors drawn for the hand check (finer direction 4) | `analysis/rq3_hand_check.py sample` |
| `hand_check_review.csv` | the reader's verdict for each of the 100 items (first reading kept beside the final one) | hand reading |
| `hand_check_summary.md` | shares of each verdict with Wilson 95% intervals, overall and per category | `analysis/rq3_hand_check.py summarize` |

## Definitions decided for RQ3 (2026-11-18)

The harness stores an error type for every object (`rope_runner/scoring.py`). Three of its rules differ from the task description, so RQ3 re-classifies the stored labels in `analysis/rq3_table3.py`; the harness is unchanged. The fourth point is the salience definition for Figure 3.

1. **Invented vs borrowed.** The harness calls a wrong label "invented" when it is not one of the five target classes. Most of those labels (54 to 65%, depending on model and probe) name an object that ROPE annotates elsewhere in the same image (the entry's `object_set`). RQ3 splits them: **borrowed** (the class of another of the five boxes), **in-image** (annotated in the image, but not one of the five boxes) and **invented** (not annotated in the image). Both earlier definitions can be rebuilt from these three.
2. **B labelled A.** The harness counts "inertia" only on AAAAB (box 5 labelled A); on BAAAA the same error is "borrowed". RQ3 counts **B=A in both orders** and keeps AAAAB and BAAAA as separate rows. Under `default`, B is the first box written in BAAAA, and `single` has no earlier answers at all, so B=A by itself is not proof of self-induced inertia; the contrast between probes and orders is.
3. **Calls cut at the token limit.** Team rule: every object answered by a call with `finish_reason == "length"` is wrong. RQ3 gives these objects their own category, **truncated**, instead of leaving them in "unparsed" or scoring a cut answer that happens to parse. With this rule, `correct` equals Table 1's accuracy.
4. **Salience (Figure 3).** The working definition stays: the box's area rank among the five boxes, plus its distance from the image centre. Both come from ROPE's box coordinates and image size.

## Categories

Each scored object gets exactly one category, checked in this order:

| category | rule |
|---|---|
| truncated | the call that answers the object hit `max_tokens` (wrong even if the cut answer parses) |
| unparsed | no label recovered from an answer that was not cut |
| correct | label = gold |
| B=A | Adversarial only: the odd box B (AAAAB box 5, BAAAA box 1) labelled A, the class of the other four boxes |
| borrowed | label = the class of another of the five target boxes |
| off-list | label not in the split's 50-class candidate list (a formatting failure, not a hallucination) |
| in-image | in the candidate list, not a target class, but in the image's `object_set` |
| invented | in the candidate list and not in the image's `object_set` |

`object_set` lists every class annotated in the image, with ADE's alternative names (for example `person`, `individual`, `someone`) and background classes such as `wall` or `sky`. Matching is on the exact lower-case class name. In-image means the class is annotated somewhere in the image, not that the model looked at that object. Invented can still name an object that is in the image but not annotated; the hand reading of 100 errors (finer direction 4) will estimate how often.

## Inputs and how the tables were made

The RQ1 files of the four models are on four branches. They were read unchanged (8 files per model, 10,326 rows each):

| model | branch | commit |
|---|---|---|
| `mimo-sft-2508` | `rq1/mimo-sft-2508` | `0112cf1` |
| `mimo-rl-2508` | `rq2/forcing-results` | `298832d` |
| `qwen3vl-8b-instruct` | `main` | `52429fe` |
| `qwen3vl-8b-thinking` | `rq1/qwen3vl-8b-thinking` | `6830a80` |

```bash
source harness/env.sh
IN=$HOME/cse595/rq1_inputs
for pair in "mimo-sft-2508 origin/rq1/mimo-sft-2508" "mimo-rl-2508 origin/rq2/forcing-results" \
            "qwen3vl-8b-instruct origin/main" "qwen3vl-8b-thinking origin/rq1/qwen3vl-8b-thinking"; do
  set -- $pair; mkdir -p $IN/$1
  for p in $(git ls-tree --name-only $2 results/$1/ | grep -E "/rq1_$1_.*\.jsonl$"); do
    git show $2:$p > $IN/$1/$(basename $p)
  done
done
python analysis/rq3_table3.py --out-dir results/rq3 $IN/*/rq1_*.jsonl > results/rq3/rq3_tables.md
```

Once the four models' RQ1 files are merged into one branch, `python analysis/rq3_table3.py --out-dir results/rq3 > results/rq3/rq3_tables.md` reads `results/*/rq1_*.jsonl` by itself. The script needs only the team venv (numpy) and `$ROPE_DIR` for `object_set`. `analysis/test_rq3_table3.py` tests every category on hand-made labels (`python -m pytest analysis`).

## Checks

- **Rows.** 41,304 rows (4 models x 10,326), every one matched to its ROPE entry by split, subset, entry index and image id. Every Adversarial image has four non-B boxes of one class.
- **Stored labels.** For both parsers, the harness's own `error_type`, rerun on the stored labels, gives the stored error type for every object.
- **Mapping.** Outside cut calls (197,502 objects per parser), every category maps back to the stored harness type: inertia = B=A on AAAAB; borrowed = borrowed + B=A on BAAAA; invented = in-image + invented. The other 9,018 objects are truncated.
- **Accuracy.** `correct` equals the tolerant and strict accuracy in each model's `rq1_table1.csv` in all 160 cells (5 subsets x 2 probes x 2 splits x 2 parsers x 4 models; largest difference 5e-07, the CSVs' rounding).

## Composition of the errors (tolerant, % of wrong objects, all five subsets pooled)

The items are the same for every model, so rows of one split can be compared across models. B=A exists only on Adversarial (1,680 of 12,935 Seen and 3,340 of 12,880 Unseen objects). Table 3 itself (per subset, as % of all objects) is in `rq3_tables.md`.

| model | probe | split | n wrong / n obj | truncated | unparsed | B=A | borrowed | off-list | in-image | invented |
|---|---|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | default | Seen | 4574 / 12935 | 16.0 | 0.0 | 1.7 | 31.9 | 0.7 | 25.1 | 24.5 |
| mimo-sft-2508 | default | Unseen | 4994 / 12880 | 16.0 | 0.0 | 4.6 | 30.1 | 0.3 | 29.7 | 19.3 |
| mimo-sft-2508 | single | Seen | 3816 / 12935 | 3.8 | 0.0 | 1.0 | 32.0 | 1.5 | 31.2 | 30.4 |
| mimo-sft-2508 | single | Unseen | 4577 / 12880 | 2.9 | 0.0 | 2.7 | 30.3 | 0.9 | 37.5 | 25.7 |
| mimo-rl-2508 | default | Seen | 4598 / 12935 | 31.6 | 0.2 | 1.4 | 25.4 | 0.0 | 19.5 | 21.8 |
| mimo-rl-2508 | default | Unseen | 5114 / 12880 | 33.9 | 0.4 | 4.0 | 22.9 | 0.1 | 23.7 | 15.1 |
| mimo-rl-2508 | single | Seen | 3536 / 12935 | 3.6 | 0.0 | 1.4 | 34.9 | 0.1 | 28.4 | 31.7 |
| mimo-rl-2508 | single | Unseen | 4198 / 12880 | 3.8 | 0.0 | 3.4 | 32.2 | 0.1 | 36.4 | 24.2 |
| qwen3vl-8b-instruct | default | Seen | 2834 / 12935 | 0.0 | 0.0 | 2.7 | 40.1 | 3.7 | 30.8 | 22.6 |
| qwen3vl-8b-instruct | default | Unseen | 3553 / 12880 | 0.6 | 0.0 | 5.7 | 37.3 | 2.3 | 37.9 | 16.1 |
| qwen3vl-8b-instruct | single | Seen | 2916 / 12935 | 0.0 | 0.0 | 1.9 | 36.6 | 1.1 | 34.6 | 25.8 |
| qwen3vl-8b-instruct | single | Unseen | 3533 / 12880 | 0.0 | 0.0 | 4.0 | 36.2 | 0.9 | 40.9 | 17.9 |
| qwen3vl-8b-thinking | default | Seen | 4329 / 12935 | 36.2 | 0.0 | 1.8 | 25.3 | 0.2 | 20.9 | 15.7 |
| qwen3vl-8b-thinking | default | Unseen | 5125 / 12880 | 35.0 | 0.0 | 4.3 | 23.9 | 0.1 | 24.9 | 11.8 |
| qwen3vl-8b-thinking | single | Seen | 3488 / 12935 | 5.1 | 0.0 | 1.8 | 34.9 | 0.1 | 34.5 | 23.7 |
| qwen3vl-8b-thinking | single | Unseen | 4133 / 12880 | 4.2 | 0.0 | 4.4 | 35.2 | 0.1 | 39.2 | 17.0 |

## The odd box B: share labelled A (tolerant, % of B boxes)

168 Seen and 334 Unseen images per order. A truncated B box counts as truncated, not as B=A. Section (c) of `rq3_tables.md` adds B accuracy, 95% CIs and the other errors.

| model | AAAAB default | AAAAB single | BAAAA default | BAAAA single |
|---|---|---|---|---|
| mimo-sft-2508, Seen | 26.2 | 11.9 | 21.4 | 11.9 |
| mimo-sft-2508, Unseen | 34.1 | 15.9 | 34.1 | 21.0 |
| mimo-rl-2508, Seen | 20.8 | 12.5 | 17.9 | 16.1 |
| mimo-rl-2508, Unseen | 29.3 | 18.9 | 32.6 | 24.0 |
| qwen3vl-8b-instruct, Seen | 26.8 | 14.9 | 18.5 | 18.5 |
| qwen3vl-8b-instruct, Unseen | 35.9 | 20.1 | 25.1 | 22.8 |
| qwen3vl-8b-thinking, Seen | 25.6 | 17.9 | 22.0 | 19.6 |
| qwen3vl-8b-thinking, Unseen | 32.0 | 26.6 | 33.2 | 27.8 |

## Notes for the team

These are descriptive. No paired test between probes or models has been run on the error types yet.

1. **Under `default`, truncation is the largest error type of both reasoning models.**
   - Truncated objects are 31.6 to 33.9% of MiMo-RL's errors and 35.0 to 36.2% of Qwen-Thinking's, against 16.0% for MiMo-SFT and at most 0.6% for Qwen-Instruct.
   - Under `single` it is 2.9 to 5.1% for the three thinking models.
   - A truncated object has no label, so it is neither a hallucination nor a correct answer. Error-type shares under `default` should be read with this in mind.
2. **Most labels the harness calls "invented" name an object annotated in the image.**
   - In-image exceeds invented in every Unseen row and in six of eight Seen rows; the exceptions are MiMo-RL on Seen.
   - Pooled over splits, in-image is 54 to 65% of in-image + invented.
3. **Borrowed and in-image are the two largest error types that carry a label.**
   - Borrowed is the largest in all eight Seen rows, and in-image in seven of eight Unseen rows (MiMo-SFT `default` is the exception).
   - Borrowed is 22.9 to 40.1% of errors, highest for Qwen-Instruct under `default`; in-image is 19.5 to 40.9%.
4. **B=A is common under both probes.**
   - On Unseen under `default`, 29.3 to 35.9% of B boxes in AAAAB and 25.1 to 34.1% in BAAAA are labelled A.
   - Under `single`, where the model has given no earlier answer, it is still 15.9 to 26.6% (AAAAB) and 21.0 to 27.8% (BAAAA).
   - For three models, B=A under `default` is as high in BAAAA, where B is written first, as in AAAAB. Qwen-Instruct is the exception (25.1 vs 35.9 on Unseen).
   - So a large part of B=A comes from the image itself (four boxes of one class), not from the model's own earlier answers. The self-induced part is the contrast between AAAAB `default` and `single` (and the forcing probes in Table 4).
5. **Strict and tolerant give the same picture for three models.** For MiMo-RL `single`, the strict parse moves 29.5% of all objects to off-list (its `\boxed{class}` habit), which hides 8.4 points of in-image + invented. The tolerant table is the one to read for MiMo-RL.

## Paired tests (`rq3_paired.md`, `analysis/rq3_paired.py`)

Every comparison is paired on the same objects: exact McNemar on the discordant objects, a 95% paired bootstrap CI over images (2,000 reps; an image is a picture inside one split, so its AAAAB and BAAAA versions are drawn together), and Holm inside each table and parser. diff = y - x in points of all objects (all five subsets pooled) or, for B=A, of B boxes. `rq3_paired.md` also gives the strict parse and the diff on objects that neither condition's call cut.

Reasoning version vs non-reasoning version (tolerant):

| comparison | probe | category | Seen: diff [95% CI], Holm p | Unseen: diff [95% CI], Holm p |
|---|---|---|---|---|
| mimo-sft-2508 -> mimo-rl-2508 | default | truncated | +5.6 [+4.4, +6.9], 1.5e-80 | +7.3 [+5.9, +8.6], 2.6e-114 |
| mimo-sft-2508 -> mimo-rl-2508 | default | borrowed | -2.3 [-2.9, -1.6], 1.4e-16 | -2.6 [-3.2, -1.9], 4.2e-22 |
| mimo-sft-2508 -> mimo-rl-2508 | default | in-image | -2.0 [-2.5, -1.5], 5.3e-19 | -2.1 [-2.8, -1.5], 5.0e-18 |
| mimo-sft-2508 -> mimo-rl-2508 | default | invented | -0.9 [-1.5, -0.3], 0.002 | -1.5 [-2.1, -0.9], 8.5e-10 |
| mimo-sft-2508 -> mimo-rl-2508 | single | truncated | -0.1 [-0.4, +0.1], 1.000 | +0.2 [-0.0, +0.4], 0.917 |
| mimo-sft-2508 -> mimo-rl-2508 | single | borrowed | +0.1 [-0.4, +0.6], 1.000 | -0.3 [-0.8, +0.3], 1.000 |
| mimo-sft-2508 -> mimo-rl-2508 | single | in-image | -1.5 [-1.9, -1.0], 5.4e-11 | -1.5 [-2.1, -0.9], 4.6e-09 |
| mimo-sft-2508 -> mimo-rl-2508 | single | invented | -0.3 [-0.8, +0.2], 1.000 | -1.2 [-1.8, -0.6], 1.8e-06 |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | truncated | +12.1 [+10.7, +13.5], <1e-300 | +13.8 [+12.3, +15.4], <1e-300 |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | borrowed | -0.3 [-0.8, +0.2], 1.000 | -0.8 [-1.4, -0.2], 0.016 |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | in-image | +0.2 [-0.3, +0.8], 1.000 | -0.6 [-1.3, +0.2], 0.170 |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | invented | +0.3 [-0.3, +0.9], 1.000 | +0.2 [-0.3, +0.7], 1.000 |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | truncated | +1.4 [+1.2, +1.6], 1.9e-52 | +1.3 [+1.1, +1.6], 5.8e-51 |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | borrowed | +1.2 [+0.7, +1.6], 1.5e-06 | +1.4 [+0.8, +1.9], 7.8e-08 |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | in-image | +1.5 [+1.0, +2.0], 5.3e-11 | +1.4 [+0.7, +2.0], 9.0e-08 |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | invented | +0.6 [+0.1, +1.1], 0.097 | +0.5 [+0.1, +1.0], 0.051 |

B=A on the odd box B (tolerant, points of B boxes):

| comparison | order | Seen: diff [95% CI], Holm p | Unseen: diff [95% CI], Holm p |
|---|---|---|---|
| mimo-sft-2508 -> mimo-rl-2508, default | AAAAB | -5.4 [-11.3, +0.0], 0.940 | -4.8 [-9.0, -0.3], 0.623 |
| mimo-sft-2508 -> mimo-rl-2508, default | BAAAA | -3.6 [-8.9, +1.8], 1.000 | -1.5 [-5.4, +2.4], 1.000 |
| mimo-sft-2508 -> mimo-rl-2508, single | AAAAB | +0.6 [-3.6, +4.8], 1.000 | +3.0 [-0.6, +6.3], 1.000 |
| mimo-sft-2508 -> mimo-rl-2508, single | BAAAA | +4.2 [-0.6, +8.9], 1.000 | +3.0 [-0.3, +6.3], 1.000 |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking, default | AAAAB | -1.2 [-7.7, +5.4], 1.000 | -3.9 [-8.1, +0.3], 1.000 |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking, default | BAAAA | +3.6 [-2.4, +8.9], 1.000 | +8.1 [+3.6, +12.3], 0.009 |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking, single | AAAAB | +3.0 [-1.2, +7.7], 1.000 | +6.6 [+2.7, +10.5], 0.025 |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking, single | BAAAA | +1.2 [-4.2, +6.5], 1.000 | +5.1 [+1.5, +9.0], 0.192 |
| mimo-sft-2508: single -> default | AAAAB | +14.3 [+8.3, +20.2], 2.3e-04 | +18.3 [+14.1, +22.8], 1.9e-13 |
| mimo-sft-2508: single -> default | BAAAA | +9.5 [+4.2, +14.3], 0.008 | +13.2 [+8.7, +17.7], 8.7e-07 |
| mimo-rl-2508: single -> default | AAAAB | +8.3 [+3.6, +13.1], 0.021 | +10.5 [+6.0, +15.0], 1.4e-04 |
| mimo-rl-2508: single -> default | BAAAA | +1.8 [-3.0, +6.0], 1.000 | +8.7 [+4.5, +13.2], 0.002 |
| qwen3vl-8b-instruct: single -> default | AAAAB | +11.9 [+6.5, +17.9], 9.7e-04 | +15.9 [+11.7, +20.1], 1.8e-12 |
| qwen3vl-8b-instruct: single -> default | BAAAA | +0.0 [-3.6, +3.6], 1.000 | +2.4 [-0.9, +5.7], 0.861 |
| qwen3vl-8b-thinking: single -> default | AAAAB | +7.7 [+2.4, +13.1], 0.074 | +5.4 [+1.2, +9.6], 0.088 |
| qwen3vl-8b-thinking: single -> default | BAAAA | +2.4 [-3.0, +7.7], 1.000 | +5.4 [+1.8, +9.6], 0.074 |

What the tests say:

1. **MiMo: RL makes fewer label errors of every type, partly by not answering.**
   - Under `default`, RL has 5.6 (Seen) and 7.3 (Unseen) points more truncated objects, and fewer borrowed (-2.3, -2.6), in-image (-2.0, -2.1) and invented (-0.9, -1.5) errors; all Holm p <= 0.002.
   - On the objects that neither call cut, these drops are about half as large (-0.4 to -1.6 points; no test), so part of the drop is labels replaced by truncation.
   - Under `single`, where truncation does not differ, RL still makes fewer in-image errors (-1.5 on both splits) and, on Unseen, fewer invented errors (-1.2).
2. **Qwen: Thinking does not reduce label errors.**
   - Under `default`, Thinking adds 12.1 and 13.8 points of truncated objects and leaves the label errors about where they were (only borrowed on Unseen moves, -0.8, Holm p = 0.016). On uncut objects its label errors are 1.1 to 1.8 points higher (no test).
   - Under `single`, Thinking makes more borrowed (+1.2, +1.4) and more in-image errors (+1.5, +1.4); Holm p <= 1.5e-06.
3. **B=A, reasoning vs non-reasoning version:** no difference survives Holm for the MiMo pair. Qwen-Thinking labels B as A more often than Qwen-Instruct on Unseen BAAAA under `default` (+8.1, Holm p = 0.009) and on Unseen AAAAB under `single` (+6.6, Holm p = 0.025).
4. **B=A, single -> default (the self-induced part):**
   - MiMo-SFT: significant in both orders and both splits (+9.5 to +18.3), including BAAAA, where B is the first box of the answer.
   - MiMo-RL: AAAAB on both splits and BAAAA on Unseen.
   - Qwen-Instruct: AAAAB only (+11.9, +15.9); BAAAA does not move (+0.0, +2.4).
   - Qwen-Thinking: +5.4 to +7.7, none significant after Holm (Holm p 0.074 to 0.088, except BAAAA Seen).

## Figure 3 (`rq3_figure3.png`, `rq3_figure3.md`, `analysis/rq3_figure3.py`)

Covariates per object, from ROPE's annotation files:

- **size**: box area as a share of the image (log10 in the models);
- **area rank**: rank of the box's area among the five boxes (1 = largest);
- **centre distance**: distance of the box centre from the image centre in normalised coordinates, 0 = centre, 1 = corner;
- **frequency**: training images that contain the gold class in its source dataset (`class_frequency.csv`), log10, z-scored within each source because COCO and ADE20K differ in size. All 25,815 objects have a count (12,300 COCO and 13,515 ADE objects; see "Class frequency"). Until 2026-12-04 the ADE counts came from the 150-class table, which left 1,009 ADE objects without a count.

ROPE's box coordinates are in the frame of each entry's `size` field. Most bbox PNGs are rescaled copies of that frame with a strip added on top for the obj tags (see the hand check section), but size share, rank and normalised position do not depend on the scale, so the covariates are computed in the JSON frame.

Logistic regressions are fitted by GEE (binomial, exchangeable working correlation, cluster-robust SEs) with the picture as the group (split + PNG stem; a picture's five boxes and its AAAAB and BAAAA versions form one group). Each fit is one model x probe and adjusts for subset, split and source. Odds ratios are per 1 SD for size, centre distance, frequency, similarity and gap, and per rank step for area rank. `*`: p < 0.05 (not adjusted across fits).

| model | probe | area rank | centre distance | frequency, all with a count | frequency, without person | frequency, COCO | frequency, ADE | correct alone |
|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | default | 0.93 [0.91, 0.96]* | 0.95 [0.92, 0.98]* | 1.32 [1.26, 1.38]* | 0.95 [0.91, 1.00]* | 1.46 [1.37, 1.56]* | 1.22 [1.15, 1.30]* | 9.74 [8.97, 10.58]* |
| mimo-sft-2508 | single | 0.92 [0.89, 0.95]* | 0.97 [0.93, 1.00]* | 1.09 [1.05, 1.14]* | 0.92 [0.87, 0.96]* | 0.97 [0.91, 1.03] | 1.18 [1.11, 1.25]* | - |
| mimo-rl-2508 | default | 0.95 [0.93, 0.98]* | 0.96 [0.93, 0.98]* | 1.33 [1.28, 1.40]* | 1.00 [0.95, 1.04] | 1.44 [1.35, 1.53]* | 1.26 [1.18, 1.34]* | 11.79 [10.77, 12.90]* |
| mimo-rl-2508 | single | 0.93 [0.90, 0.96]* | 0.94 [0.91, 0.98]* | 1.21 [1.16, 1.27]* | 0.95 [0.90, 1.00] | 1.17 [1.10, 1.25]* | 1.24 [1.15, 1.32]* | - |
| qwen3vl-8b-instruct | default | 0.94 [0.91, 0.97]* | 0.96 [0.93, 1.00]* | 1.32 [1.25, 1.40]* | 0.92 [0.87, 0.98]* | 1.61 [1.49, 1.75]* | 1.16 [1.07, 1.25]* | 78.39 [69.41, 88.54]* |
| qwen3vl-8b-instruct | single | 0.95 [0.92, 0.99]* | 1.00 [0.96, 1.04] | 1.27 [1.20, 1.35]* | 0.96 [0.90, 1.01] | 1.43 [1.33, 1.54]* | 1.18 [1.09, 1.27]* | - |
| qwen3vl-8b-thinking | default | 0.93 [0.91, 0.95]* | 0.95 [0.92, 0.97]* | 1.36 [1.29, 1.43]* | 0.98 [0.93, 1.03] | 1.57 [1.47, 1.68]* | 1.22 [1.14, 1.31]* | 15.44 [14.07, 16.94]* |
| qwen3vl-8b-thinking | single | 0.94 [0.91, 0.97]* | 0.99 [0.96, 1.03] | 1.35 [1.29, 1.43]* | 0.97 [0.92, 1.02] | 1.51 [1.40, 1.62]* | 1.25 [1.17, 1.34]* | - |

1. **Smaller boxes are harder.** Each step down in area rank lowers the odds of a correct answer (OR 0.92 to 0.95 in all eight fits). Size share itself adds little once rank is in the model, since the two are correlated (see `rq3_figure3.md`); the binned plot shows accuracy rising with size share.
2. **Boxes far from the centre are slightly harder** (OR 0.94 to 0.97 per SD in six of eight fits; not for the two Qwen models under `single`).
3. **More frequent classes are easier; without person the effect is weak.** (Rewritten 2026-12-04 with the full ADE20K counts; see "Class frequency".)
   - On all objects, more frequent classes are easier in all eight fits (OR 1.09 to 1.36 per SD).
   - COCO alone (unchanged): OR 1.17 to 1.61 in seven of eight fits. Person is 33% of the COCO objects and fills the top frequency quintile.
   - ADE alone: more frequent classes are easier in all eight fits (OR 1.16 to 1.26).
   - Without person: OR 0.92 to 1.00, below 1 and significant in three of eight fits.
   - The first version of the counts (150-class table, 46 ADE classes) gave a different picture: ADE alone 0.96 to 1.08 (one of eight significant), and without person 0.79 to 0.89 in all eight fits, which this README called a sign flip. That conclusion does not hold with the full counts.
   - What changed it. A check run, not committed, used the new counts for only the 46 classes counted before: ADE alone 1.01 to 1.16 (seven of eight significant), without person 0.82 to 0.93 (eight of eight). So the corrected counts already make the ADE effect positive. The 17 added classes, which are rarer (median 780 training images against 1,903) and 14 of which are object parts, make it stronger and remove most of the effect without person.
   - With 53 COCO and 63 ADE classes, frequency is close to class identity, and the regressions do not model clustering by class. The result depends on which classes are counted, so it should be reported with that caveat. The figure's frequency panel leaves person out.
4. **Under `default`, the strongest predictor is whether the model gets the object right when asked alone** (OR 9.7 for MiMo-SFT, 11.8 for MiMo-RL, 15.4 for Qwen-Thinking and 78.4 for Qwen-Instruct).

**Strict parse.** Every fit above (and every B=A fit below) was repeated with correctness and B=A read from the official strict parser (sections (c) and (d) of `rq3_figure3.md`). Of the 232 coefficients of the covariates shown in these tables, none changes direction. Seven cross p = 0.05, all for MiMo-RL, whose `single` answers the strict parser often cannot read (`\boxed{class}`): six are the size term (for example `single`, all objects: 1.00 tolerant, 0.94 strict) and one is area rank in the ADE-only fit. The conclusions above hold under both parsers.

## Finer directions 1-3 (`rq3_figure3_finer.png`)

B=A on Adversarial B boxes (truncated B boxes left out), same regression set-up:

- **direction 1, A-B similarity**: cosine between the class names of A and B with sentence-transformers/all-mpnet-base-v2, from Xingjian's `harness/configs/class_similarity.json` (branch `rq2/forcing-probes`; the same table as his C near / far probe);
- **direction 2, B-A gap**: the gap between the B box and the nearest A box (0 if they touch or overlap), divided by the image diagonal;
- **direction 3, B correct alone**: whether the same model names B correctly under `single`, as a covariate for `default`.

| model | probe | B-A gap | A-B similarity | B size | B correct alone |
|---|---|---|---|---|---|
| mimo-sft-2508 | default | 0.66 [0.53, 0.83]* | 0.95 [0.78, 1.16] | 0.93 [0.71, 1.22] | 0.32 [0.22, 0.45]* |
| mimo-sft-2508 | single | 0.66 [0.48, 0.90]* | 1.15 [0.91, 1.45] | 1.02 [0.75, 1.39] | - |
| mimo-rl-2508 | default | 0.63 [0.49, 0.81]* | 0.88 [0.72, 1.09] | 0.72 [0.55, 0.94]* | 0.18 [0.12, 0.27]* |
| mimo-rl-2508 | single | 0.60 [0.41, 0.87]* | 1.08 [0.86, 1.36] | 1.09 [0.81, 1.46] | - |
| qwen3vl-8b-instruct | default | 0.50 [0.38, 0.67]* | 0.89 [0.72, 1.10] | 0.86 [0.67, 1.11] | 0.12 [0.08, 0.19]* |
| qwen3vl-8b-instruct | single | 0.60 [0.43, 0.84]* | 1.17 [0.93, 1.46] | 0.82 [0.59, 1.15] | - |
| qwen3vl-8b-thinking | default | 0.69 [0.57, 0.84]* | 0.91 [0.74, 1.11] | 0.83 [0.62, 1.11] | 0.16 [0.10, 0.25]* |
| qwen3vl-8b-thinking | single | 0.72 [0.54, 0.97]* | 0.98 [0.78, 1.24] | 0.83 [0.61, 1.12] | - |

1. **Direction 1: the similarity of the class names does not predict B=A** in any fit (OR 0.88 to 1.17, every CI includes 1). The high B=A in the lowest similarity bin of the figure does not survive adjustment.
2. **Direction 2: distance does.** The closer the B box is to an A box, the more often B is labelled A (OR 0.50 to 0.72 per SD in all eight fits). It is the strongest box-level covariate of B=A under both probes.
3. **Direction 3: under `default`, B=A mostly hits B boxes the model also misses alone, but not only those.**

   | model | B=A when B is wrong alone | B=A when B is right alone |
   |---|---|---|
   | mimo-sft-2508 | 46.2% (n = 426) | 20.3% (n = 547) |
   | mimo-rl-2508 | 49.6% (n = 391) | 14.6% (n = 535) |
   | qwen3vl-8b-instruct | 53.2% (n = 404) | 10.8% (n = 600) |
   | qwen3vl-8b-thinking | 57.1% (n = 424) | 11.5% (n = 487) |

   (uncut B boxes under `default`, both orders and splits pooled; OR 0.12 to 0.32 in the regression). So 11 to 20% of the B boxes a model names correctly when asked alone still become A when all five boxes are asked together.

## Hand check of 100 errors (finer direction 4; `analysis/rq3_hand_check.py`)

- **Sample.** 100 distinct objects drawn from the tolerant label-bearing errors of all four models, both probes and both splits (pool: 20,286 borrowed, 19,858 in-image, 13,742 invented and 1,956 B=A error instances). The number per category is proportional to the pool: 36 borrowed, 36 in-image, 25 invented, 3 B=A; seed 0. An object is a box of one picture, so the same box answered wrongly by several models, or in both Adversarial orders, is drawn at most once. `hand_check_sample.jsonl` lists the 100 items.
- **Review package.** One image per item (the picture with the target box outlined in yellow, a zoom on the box, the gold label, the model's label, the other wrong answers to the box, the gold labels of the five boxes and the image's `object_set`), a `review.csv` to fill and a `review.md` that shows every item in a Markdown preview. It contains ROPE images, so it is kept outside the repository; `python analysis/rq3_hand_check.py sample --review-dir DIR --sample-out ...` rebuilds it exactly.
- **Drawing the box.** A ROPE bbox PNG is the image of the entry's `size` scaled by s = PNG width / width, with (PNG height - height x s) rows added on top for the obj tags. On 300 random entries this rule puts a red ROPE edge under 96% of the box bottoms, against 60% for scaling each axis separately.
- **Verdicts.** `gold_ok` (the gold label is a correct, clear name for the boxed object), `gold_wrong`, `ambiguous` (the gold label and another name are both reasonable, or the box does not single out one object) and `unsure`; plus `model_label_ok` (y / n). `python analysis/rq3_hand_check.py summarize DIR/review.csv` gives the shares with Wilson 95% intervals, overall and per category.
- **Reading.** All 100 items were read by Yuzhang Mei. `hand_check_review.csv` has the verdicts (without images), and `hand_check_summary.md` the shares.
- **One recoding.** 21 items were first marked `gold_ok` with `model_label_ok = y`, which the definitions do not allow, since `gold_ok` means the model is wrong. In almost all of them the model named an object related to the target: the whole (door -> cabinet, arm -> chair, pane -> window), a container or support (book -> shelf, light -> ceiling), a near-synonym (plant -> tree) or another object in the box. The reader's rule is that such a label is also a fair answer, so these 21 and item 1 (door -> cabinet, first marked `gold_ok`, `n`) were set to `ambiguous`, `y`. The file keeps the first reading in `verdict_as_read` and `model_label_ok_as_read`, and marks the 22 rows in `recoded`.

Results (100 distinct objects; Wilson 95% intervals):

| group | n | gold_ok | gold_wrong | ambiguous | gold wrong or ambiguous | model label also ok |
|---|---|---|---|---|---|---|
| all | 100 | 56 (46-65) | 5 (2-11) | 39 (30-49) | 44 (35-54) | 39 (30-49) |
| borrowed | 36 | 19 | 1 | 16 | 17 (32-63%) | 15 |
| in-image | 36 | 22 | 0 | 14 | 14 (25-55%) | 13 |
| invented | 25 | 13 | 3 | 9 | 12 (30-67%) | 10 |
| B=A | 3 | 2 | 1 | 0 | 1 | 1 |

1. **44% of the sampled label-bearing errors have a gold label that is wrong (5%) or ambiguous (39%).** In 39% the model's label is also an acceptable name for the boxed object; in 3 of the 5 `gold_wrong` items the model's label is the right one.
2. **Most ambiguous items are naming conflicts, not perception failures.** 22 of the 39 are the model naming a related object (part and whole, container, near-synonym), and 7 are boxes that contain two candidate objects (for example a truck with a horse's head in front).
3. **Occlusion alone did not make a gold label doubtful:** the 2 items noted as occluded are both `gold_ok`.
4. The categories do not differ much (39 to 48% wrong or ambiguous, with wide intervals at n = 25 to 36). No item was `unsure`.

So the error rates of Table 3 are upper bounds on true recognition errors: in 39 of these 100 errors, a human reader accepts the model's label as a name for the boxed object.

## Class frequency (`class_frequency.csv`, `analysis/rq3_class_frequency.py`)

- **COCO**: instances (and images) per category in the official COCO 2017 train annotations (`annotations_trainval2017.zip`, SHA-256 `113a836d90195ee1f884e704da6304dfaaecff1f023f49b6ca93c4aaae470268`). Every ROPE COCO class is one of the 80 COCO categories.
- **ADE20K (since 2026-12-04)**: training images that contain the class, as an object or as a part, and its instances in them, from the full index of the release ADE20K_2021_17_01 (`index_ade20k.pkl`, 3,688 classes, 25,574 training images; https://groups.csail.mit.edu/vision/datasets/ADE20K/toolkit/index_ade20k.pkl, linked from https://github.com/CSAILVision/ADE20K and downloadable without sign-in; 817,537,016 bytes, SHA-256 `3022b39cd73f1d3a963ecb4090f4f504e70468b8100e7a8cf564e9134b9b7081`). `analysis/rq3_ade_frequency.py` rewrites the ADE rows of the CSV and copies the COCO rows unchanged. The pickle is read with an unpickler that accepts only the three numpy types the file uses.
  - **Matching.** An index class matches a ROPE class when one of its comma-separated names equals the ROPE class (`floors` falls back to `floor`). A ROPE class takes the union of the images of all its matches (`matched_name` lists them, most frequent first). Five matches name another object and are left out: for `pot` the toilet entry and `pot, flowerpot` (ROPE's class flowerpot); for `wheel` the bicycle and steering-wheel entries; for `light source` the entry `light, light source` (ROPE's class light).
  - **Coverage.** All 63 ROPE ADE classes now have a count, including the 17 the 150-class table lacked (apron, arm, balcony, drawer, floors, handle, head, leg, license plate, light source, pane, price tag, rim, roof, shutter, spotlight, windshield; 23 to 10,779 training images).
  - **Changes for the 46 classes counted before.** Over these classes the log counts correlate at 0.95 with the old ones; the median class has 1.21 times as many training images, since the full release has more images than the benchmark. Seven change by more than a factor of 1.5. Two old counts belonged to other objects: `pot` had the toilet count (395, now 630) and `wheel` the bicycle count (347, now 1,109), because the 150-class table lists pot as a toilet name and wheel as a bicycle name. Five now add part entries or more entries of the same object: `bag` 531 to 920, `base` 411 to 1,667, `column` 800 to 2,331, `window` 4,688 to 9,091 (windows annotated as parts of buildings), and `mountain` 1,691 to 2,598.
  - **First version (until 2026-12-04)**: `objectInfo150.csv` of the ADE20K scene-parsing benchmark (https://github.com/CSAILVision/sceneparsing, master `e202229`; SHA-256 `5a2c5061143dd3fe55a360960eb71d92ed018fc72e000aa2e7e3fb0399f7a348`), 46 of 63 classes, 12,506 of the 13,515 ROPE ADE objects.
- **Measure.** Training images with the class, for both sources. `class_frequency.csv` also keeps instance counts for both sources.

## Reproducing the analyses after Table 3

```bash
source harness/env.sh
IN=$HOME/cse595/rq1_inputs                     # the RQ1 files, extracted as above
python analysis/rq3_paired.py --out-dir results/rq3 $IN/*/rq1_*.jsonl > results/rq3/rq3_paired.md
curl -sSfL -o <dir>/objectInfo150.csv https://raw.githubusercontent.com/CSAILVision/sceneparsing/master/objectInfo150.csv
python analysis/rq3_class_frequency.py --coco-instances <coco>/annotations/instances_train2017.json \
    --ade150 <dir>/objectInfo150.csv > <dir>/class_frequency_150.csv
curl -sSfL -o <dir>/index_ade20k.pkl https://groups.csail.mit.edu/vision/datasets/ADE20K/toolkit/index_ade20k.pkl
python analysis/rq3_ade_frequency.py --index <dir>/index_ade20k.pkl --frequency <dir>/class_frequency_150.csv \
    > results/rq3/class_frequency.csv
git show origin/rq2/forcing-probes:harness/configs/class_similarity.json > $IN/class_similarity.json
# a Python 3.11 venv with numpy 2.2.6, pandas, statsmodels 0.15, matplotlib 3.11 (the team venv has none of the last three)
$PLOT_PY analysis/rq3_figure3.py --similarity $IN/class_similarity.json --out-dir results/rq3 $IN/*/rq1_*.jsonl \
    > results/rq3/rq3_figure3.md
$PLOT_PY analysis/rq3_hand_check.py sample --review-dir <outside the repo> \
    --sample-out results/rq3/hand_check_sample.jsonl $IN/*/rq1_*.jsonl
```

`python -m pytest analysis` runs the CPU tests of all RQ3 scripts in the team venv.

## Open items

- **Report sentences on frequency.** Done in this README on 2026-12-04 (full ADE20K counts, `rq3_figure3.py` rerun). The report's frequency sentences, once `taxonomy.tex` exists, should follow point 3 of "Figure 3" above, not the first version.
