# RQ2 thinking-budget sweep

Files: results/<model>/budget_<model>_<split>_<b0..b8192|nothink>.jsonl (34 files) and, as the RQ1 reference, each model's rq1_<model>_default_<split>.jsonl and rq1_<model>_adversarial_default_<split>.jsonl.

## (a) B accuracy, B = A and the Heterogeneous control by budget (%)

Tolerant parse; cut calls wrong. 95% CI = bootstrap over images. Thinking tokens = median per call; forced = share of calls closed by truncate-and-close; cut = share of calls ending at a token limit (under truncate-and-close: the 128-token answer was cut, which happens when the model keeps reasoning after the forced close). 'Uncut B' columns: the same rates over B objects whose call was not cut.

| model | split | condition | n B | B accuracy [95% CI] | B = A [95% CI] | control acc. [95% CI] | thinking tokens | forced % | cut % | uncut B: n / acc. / B = A |
|---|---|---|---|---|---|---|---|---|---|---|
| MiMo-VL-7B-SFT | Seen | /no_think | 336 | 49.7 [43.2, 56.5] | 24.7 [18.8, 31.0] | 54.0 [51.1, 56.7] | 7 | 0.0 | 0.0 | 336 / 49.7 / 24.7 |
| MiMo-VL-7B-SFT | Seen | budget 0 | 336 | 49.1 [42.0, 56.0] | 28.3 [22.6, 34.5] | 53.2 [50.4, 56.0] | 0 | 100.0 | 0.0 | 336 / 49.1 / 28.3 |
| MiMo-VL-7B-SFT | Seen | budget 128 | 336 | 51.5 [44.6, 58.3] | 25.6 [20.2, 31.5] | 54.2 [51.3, 57.1] | 128 | 70.5 | 0.3 | 336 / 51.5 / 25.6 |
| MiMo-VL-7B-SFT | Seen | budget 512 | 336 | 51.5 [44.9, 58.0] | 24.1 [18.2, 30.1] | 54.7 [51.9, 57.6] | 170 | 15.3 | 0.0 | 336 / 51.5 / 24.1 |
| MiMo-VL-7B-SFT | Seen | budget 2048 | 336 | 52.4 [45.2, 59.2] | 24.4 [19.0, 30.1] | 55.2 [52.4, 58.0] | 171 | 11.0 | 0.0 | 336 / 52.4 / 24.4 |
| MiMo-VL-7B-SFT | Seen | budget 8192 | 336 | 52.4 [45.5, 59.2] | 25.0 [19.3, 31.0] | 55.1 [52.3, 57.9] | 172 | 8.0 | 0.0 | 336 / 52.4 / 25.0 |
| MiMo-VL-7B-SFT | Seen | RQ1 run (cut = wrong) | 336 | 51.5 [44.9, 58.3] | 23.8 [17.9, 29.8] | 49.4 [46.1, 52.6] | 169 | 0.0 | 7.9 | 328 / 52.7 / 24.4 |
| MiMo-VL-7B-SFT | Unseen | /no_think | 668 | 41.5 [36.8, 46.1] | 38.0 [33.5, 42.5] | 46.0 [43.3, 48.9] | 7 | 0.0 | 0.0 | 668 / 41.5 / 38.0 |
| MiMo-VL-7B-SFT | Unseen | budget 0 | 668 | 40.7 [36.1, 45.4] | 41.0 [36.4, 45.5] | 45.9 [43.2, 48.8] | 0 | 100.0 | 0.0 | 668 / 40.7 / 41.0 |
| MiMo-VL-7B-SFT | Unseen | budget 128 | 668 | 42.7 [37.9, 47.5] | 35.8 [31.4, 40.4] | 46.4 [43.4, 49.3] | 128 | 72.3 | 0.4 | 667 / 42.7 / 35.8 |
| MiMo-VL-7B-SFT | Unseen | budget 512 | 668 | 43.4 [38.8, 48.2] | 34.4 [29.9, 39.1] | 47.1 [44.1, 49.8] | 186 | 15.6 | 0.2 | 666 / 43.5 / 34.5 |
| MiMo-VL-7B-SFT | Unseen | budget 2048 | 668 | 42.7 [38.0, 47.3] | 35.6 [31.0, 40.3] | 48.2 [45.4, 51.1] | 186 | 6.6 | 0.1 | 668 / 42.7 / 35.6 |
| MiMo-VL-7B-SFT | Unseen | budget 8192 | 668 | 43.4 [38.8, 48.2] | 34.0 [29.5, 38.8] | 46.9 [44.1, 49.7] | 186 | 5.0 | 0.1 | 668 / 43.4 / 34.0 |
| MiMo-VL-7B-SFT | Unseen | RQ1 run (cut = wrong) | 668 | 42.1 [37.7, 46.9] | 34.1 [29.5, 38.6] | 42.1 [38.9, 45.5] | 185 | 0.0 | 5.8 | 645 / 43.6 / 35.3 |
| MiMo-VL-7B-RL | Seen | /no_think | 336 | 52.7 [45.8, 59.5] | 25.3 [19.9, 31.0] | 52.7 [49.7, 55.7] | 7 | 0.0 | 0.0 | 336 / 52.7 / 25.3 |
| MiMo-VL-7B-RL | Seen | budget 0 | 336 | 53.6 [46.7, 60.4] | 25.0 [19.3, 31.2] | 51.7 [48.7, 54.7] | 0 | 100.0 | 0.0 | 336 / 53.6 / 25.0 |
| MiMo-VL-7B-RL | Seen | budget 128 | 336 | 55.7 [48.5, 62.5] | 19.6 [14.3, 25.0] | 54.0 [50.9, 56.8] | 128 | 94.4 | 0.8 | 335 / 55.8 / 19.7 |
| MiMo-VL-7B-RL | Seen | budget 512 | 336 | 55.4 [48.5, 61.3] | 21.4 [16.1, 27.1] | 54.0 [50.8, 57.2] | 512 | 56.3 | 4.9 | 329 / 56.5 / 21.9 |
| MiMo-VL-7B-RL | Seen | budget 2048 | 336 | 56.2 [49.4, 63.1] | 19.6 [14.3, 25.3] | 53.3 [49.8, 56.7] | 655 | 25.2 | 8.6 | 320 / 59.1 / 20.6 |
| MiMo-VL-7B-RL | Seen | budget 8192 | 336 | 55.7 [48.5, 62.8] | 20.8 [15.2, 26.5] | 54.2 [50.9, 57.8] | 667 | 13.6 | 5.2 | 328 / 57.0 / 21.3 |
| MiMo-VL-7B-RL | Seen | RQ1 run (cut = wrong) | 336 | 54.2 [47.3, 61.0] | 19.3 [14.3, 24.7] | 48.1 [44.3, 51.7] | 703 | 0.0 | 13.7 | 315 / 57.8 / 20.6 |
| MiMo-VL-7B-RL | Unseen | /no_think | 668 | 38.9 [34.4, 43.4] | 39.4 [34.9, 43.7] | 45.6 [42.4, 48.7] | 7 | 0.0 | 0.0 | 668 / 38.9 / 39.4 |
| MiMo-VL-7B-RL | Unseen | budget 0 | 668 | 38.5 [34.0, 43.0] | 42.1 [37.7, 46.7] | 45.3 [42.2, 48.5] | 0 | 100.0 | 0.1 | 668 / 38.5 / 42.1 |
| MiMo-VL-7B-RL | Unseen | budget 128 | 668 | 42.2 [37.7, 46.7] | 36.5 [32.2, 41.2] | 45.0 [41.9, 48.0] | 128 | 96.9 | 1.8 | 664 / 42.5 / 36.7 |
| MiMo-VL-7B-RL | Unseen | budget 512 | 668 | 45.7 [40.7, 50.1] | 32.5 [28.0, 37.0] | 44.8 [41.4, 48.3] | 512 | 61.7 | 4.4 | 652 / 46.8 / 33.3 |
| MiMo-VL-7B-RL | Unseen | budget 2048 | 668 | 45.2 [40.4, 50.0] | 30.8 [26.6, 35.0] | 41.1 [37.4, 45.0] | 952 | 29.6 | 11.7 | 617 / 48.9 / 33.4 |
| MiMo-VL-7B-RL | Unseen | budget 8192 | 668 | 45.4 [40.6, 49.9] | 33.2 [29.0, 37.4] | 44.9 [41.6, 48.4] | 906 | 12.0 | 5.1 | 654 / 46.3 / 33.9 |
| MiMo-VL-7B-RL | Unseen | RQ1 run (cut = wrong) | 668 | 43.4 [38.9, 48.2] | 31.0 [26.5, 35.3] | 41.5 [37.6, 45.2] | 932 | 0.0 | 12.5 | 611 / 47.5 / 33.9 |
| Qwen3-VL-8B-Thinking | Seen | budget 0 | 336 | 48.2 [40.8, 55.7] | 31.0 [24.7, 37.8] | 63.6 [61.2, 66.2] | 0 | 100.0 | 0.0 | 336 / 48.2 / 31.0 |
| Qwen3-VL-8B-Thinking | Seen | budget 128 | 336 | 50.3 [43.5, 57.1] | 29.5 [23.5, 35.7] | 62.4 [59.9, 65.0] | 128 | 98.0 | 0.0 | 336 / 50.3 / 29.5 |
| Qwen3-VL-8B-Thinking | Seen | budget 512 | 336 | 54.8 [47.6, 61.6] | 25.6 [19.3, 31.8] | 64.9 [62.4, 67.3] | 442 | 44.3 | 0.0 | 336 / 54.8 / 25.6 |
| Qwen3-VL-8B-Thinking | Seen | budget 2048 | 336 | 54.5 [47.0, 61.9] | 25.3 [19.0, 31.5] | 64.3 [61.8, 66.8] | 463 | 18.1 | 0.0 | 336 / 54.5 / 25.3 |
| Qwen3-VL-8B-Thinking | Seen | budget 8192 | 336 | 54.5 [47.3, 61.3] | 24.7 [18.8, 31.0] | 64.7 [62.1, 67.2] | 445 | 15.0 | 0.0 | 336 / 54.5 / 24.7 |
| Qwen3-VL-8B-Thinking | Seen | RQ1 run (cut = wrong) | 336 | 52.1 [44.9, 59.2] | 23.8 [17.9, 30.1] | 51.3 [47.4, 55.2] | 454 | 0.0 | 15.1 | 313 / 55.9 / 25.6 |
| Qwen3-VL-8B-Thinking | Unseen | budget 0 | 668 | 42.8 [37.7, 47.6] | 37.3 [32.3, 42.2] | 50.9 [48.0, 53.8] | 0 | 100.0 | 0.0 | 668 / 42.8 / 37.3 |
| Qwen3-VL-8B-Thinking | Unseen | budget 128 | 668 | 44.0 [39.1, 48.5] | 38.6 [34.0, 43.6] | 51.0 [48.3, 53.7] | 128 | 96.2 | 0.0 | 668 / 44.0 / 38.6 |
| Qwen3-VL-8B-Thinking | Unseen | budget 512 | 668 | 47.2 [42.2, 52.2] | 35.0 [30.1, 40.0] | 52.1 [49.3, 55.0] | 497 | 49.0 | 0.0 | 668 / 47.2 / 35.0 |
| Qwen3-VL-8B-Thinking | Unseen | budget 2048 | 668 | 46.6 [41.8, 51.5] | 35.2 [30.4, 40.1] | 53.3 [50.5, 56.3] | 508 | 18.6 | 0.0 | 668 / 46.6 / 35.2 |
| Qwen3-VL-8B-Thinking | Unseen | budget 8192 | 668 | 45.4 [40.3, 50.0] | 35.9 [31.4, 40.7] | 53.1 [50.3, 55.9] | 497 | 12.9 | 0.0 | 668 / 45.4 / 35.9 |
| Qwen3-VL-8B-Thinking | Unseen | RQ1 run (cut = wrong) | 668 | 41.5 [36.5, 46.4] | 32.6 [28.1, 37.3] | 42.9 [39.1, 46.9] | 484 | 0.0 | 13.1 | 598 / 46.3 / 36.5 |

## (b) Paired tests against budget 8192 (same B objects)

Exact two-sided McNemar on discordant B objects; diff = rate at 8192 minus rate at the condition, in points. Holm p: adjusted over one model's comparisons with 8192 for one measure, both splits.

| model | split | condition | measure | n | only at condition | only at 8192 | diff | p | Holm p |
|---|---|---|---|---|---|---|---|---|---|
| MiMo-VL-7B-SFT | Seen | /no_think | B = A | 336 | 28 | 29 | +0.3 | 1 | 1 |
| MiMo-VL-7B-SFT | Seen | /no_think | B accuracy | 336 | 27 | 36 | +2.7 | 0.31 | 1 |
| MiMo-VL-7B-SFT | Seen | budget 0 | B = A | 336 | 32 | 21 | -3.3 | 0.17 | 1 |
| MiMo-VL-7B-SFT | Seen | budget 0 | B accuracy | 336 | 23 | 34 | +3.3 | 0.18 | 1 |
| MiMo-VL-7B-SFT | Seen | budget 128 | B = A | 336 | 5 | 3 | -0.6 | 0.73 | 1 |
| MiMo-VL-7B-SFT | Seen | budget 128 | B accuracy | 336 | 4 | 7 | +0.9 | 0.55 | 1 |
| MiMo-VL-7B-SFT | Seen | budget 512 | B = A | 336 | 3 | 6 | +0.9 | 0.51 | 1 |
| MiMo-VL-7B-SFT | Seen | budget 512 | B accuracy | 336 | 8 | 11 | +0.9 | 0.65 | 1 |
| MiMo-VL-7B-SFT | Seen | budget 2048 | B = A | 336 | 2 | 4 | +0.6 | 0.69 | 1 |
| MiMo-VL-7B-SFT | Seen | budget 2048 | B accuracy | 336 | 6 | 6 | +0.0 | 1 | 1 |
| MiMo-VL-7B-SFT | Seen | RQ1 run (cut = wrong) | B = A | 336 | 0 | 4 | +1.2 | 0.12 | 1 |
| MiMo-VL-7B-SFT | Seen | RQ1 run (cut = wrong) | B accuracy | 336 | 5 | 8 | +0.9 | 0.58 | 1 |
| MiMo-VL-7B-SFT | Unseen | /no_think | B = A | 668 | 59 | 32 | -4.0 | 0.0061 | 0.067 |
| MiMo-VL-7B-SFT | Unseen | /no_think | B accuracy | 668 | 51 | 64 | +1.9 | 0.26 | 1 |
| MiMo-VL-7B-SFT | Unseen | budget 0 | B = A | 668 | 68 | 21 | -7.0 | 6e-07 | 7.2e-06 |
| MiMo-VL-7B-SFT | Unseen | budget 0 | B accuracy | 668 | 45 | 63 | +2.7 | 0.1 | 1 |
| MiMo-VL-7B-SFT | Unseen | budget 128 | B = A | 668 | 22 | 10 | -1.8 | 0.05 | 0.5 |
| MiMo-VL-7B-SFT | Unseen | budget 128 | B accuracy | 668 | 12 | 17 | +0.7 | 0.46 | 1 |
| MiMo-VL-7B-SFT | Unseen | budget 512 | B = A | 668 | 17 | 14 | -0.4 | 0.72 | 1 |
| MiMo-VL-7B-SFT | Unseen | budget 512 | B accuracy | 668 | 11 | 11 | +0.0 | 1 | 1 |
| MiMo-VL-7B-SFT | Unseen | budget 2048 | B = A | 668 | 21 | 10 | -1.6 | 0.071 | 0.64 |
| MiMo-VL-7B-SFT | Unseen | budget 2048 | B accuracy | 668 | 11 | 16 | +0.7 | 0.44 | 1 |
| MiMo-VL-7B-SFT | Unseen | RQ1 run (cut = wrong) | B = A | 668 | 21 | 20 | -0.1 | 1 | 1 |
| MiMo-VL-7B-SFT | Unseen | RQ1 run (cut = wrong) | B accuracy | 668 | 16 | 25 | +1.3 | 0.21 | 1 |
| MiMo-VL-7B-RL | Seen | /no_think | B = A | 336 | 29 | 14 | -4.5 | 0.032 | 0.28 |
| MiMo-VL-7B-RL | Seen | /no_think | B accuracy | 336 | 22 | 32 | +3.0 | 0.22 | 1 |
| MiMo-VL-7B-RL | Seen | budget 0 | B = A | 336 | 28 | 14 | -4.2 | 0.044 | 0.32 |
| MiMo-VL-7B-RL | Seen | budget 0 | B accuracy | 336 | 23 | 30 | +2.1 | 0.41 | 1 |
| MiMo-VL-7B-RL | Seen | budget 128 | B = A | 336 | 6 | 10 | +1.2 | 0.45 | 1 |
| MiMo-VL-7B-RL | Seen | budget 128 | B accuracy | 336 | 11 | 11 | +0.0 | 1 | 1 |
| MiMo-VL-7B-RL | Seen | budget 512 | B = A | 336 | 7 | 5 | -0.6 | 0.77 | 1 |
| MiMo-VL-7B-RL | Seen | budget 512 | B accuracy | 336 | 8 | 9 | +0.3 | 1 | 1 |
| MiMo-VL-7B-RL | Seen | budget 2048 | B = A | 336 | 5 | 9 | +1.2 | 0.42 | 1 |
| MiMo-VL-7B-RL | Seen | budget 2048 | B accuracy | 336 | 9 | 7 | -0.6 | 0.8 | 1 |
| MiMo-VL-7B-RL | Seen | RQ1 run (cut = wrong) | B = A | 336 | 5 | 10 | +1.5 | 0.3 | 1 |
| MiMo-VL-7B-RL | Seen | RQ1 run (cut = wrong) | B accuracy | 336 | 8 | 13 | +1.5 | 0.38 | 1 |
| MiMo-VL-7B-RL | Unseen | /no_think | B = A | 668 | 70 | 29 | -6.1 | 4.6e-05 | 0.00051 |
| MiMo-VL-7B-RL | Unseen | /no_think | B accuracy | 668 | 31 | 74 | +6.4 | 3.3e-05 | 0.00036 |
| MiMo-VL-7B-RL | Unseen | budget 0 | B = A | 668 | 83 | 24 | -8.8 | 8.6e-09 | 1e-07 |
| MiMo-VL-7B-RL | Unseen | budget 0 | B accuracy | 668 | 33 | 79 | +6.9 | 1.6e-05 | 0.0002 |
| MiMo-VL-7B-RL | Unseen | budget 128 | B = A | 668 | 40 | 18 | -3.3 | 0.0054 | 0.054 |
| MiMo-VL-7B-RL | Unseen | budget 128 | B accuracy | 668 | 23 | 44 | +3.1 | 0.014 | 0.14 |
| MiMo-VL-7B-RL | Unseen | budget 512 | B = A | 668 | 22 | 27 | +0.7 | 0.57 | 1 |
| MiMo-VL-7B-RL | Unseen | budget 512 | B accuracy | 668 | 29 | 27 | -0.3 | 0.89 | 1 |
| MiMo-VL-7B-RL | Unseen | budget 2048 | B = A | 668 | 19 | 35 | +2.4 | 0.04 | 0.32 |
| MiMo-VL-7B-RL | Unseen | budget 2048 | B accuracy | 668 | 28 | 29 | +0.1 | 1 | 1 |
| MiMo-VL-7B-RL | Unseen | RQ1 run (cut = wrong) | B = A | 668 | 19 | 34 | +2.2 | 0.053 | 0.32 |
| MiMo-VL-7B-RL | Unseen | RQ1 run (cut = wrong) | B accuracy | 668 | 25 | 38 | +1.9 | 0.13 | 1 |
| Qwen3-VL-8B-Thinking | Seen | budget 0 | B = A | 336 | 35 | 14 | -6.2 | 0.0038 | 0.034 |
| Qwen3-VL-8B-Thinking | Seen | budget 0 | B accuracy | 336 | 12 | 33 | +6.2 | 0.0025 | 0.022 |
| Qwen3-VL-8B-Thinking | Seen | budget 128 | B = A | 336 | 24 | 8 | -4.8 | 0.007 | 0.056 |
| Qwen3-VL-8B-Thinking | Seen | budget 128 | B accuracy | 336 | 6 | 20 | +4.2 | 0.0094 | 0.075 |
| Qwen3-VL-8B-Thinking | Seen | budget 512 | B = A | 336 | 7 | 4 | -0.9 | 0.55 | 1 |
| Qwen3-VL-8B-Thinking | Seen | budget 512 | B accuracy | 336 | 10 | 9 | -0.3 | 1 | 1 |
| Qwen3-VL-8B-Thinking | Seen | budget 2048 | B = A | 336 | 6 | 4 | -0.6 | 0.75 | 1 |
| Qwen3-VL-8B-Thinking | Seen | budget 2048 | B accuracy | 336 | 9 | 9 | +0.0 | 1 | 1 |
| Qwen3-VL-8B-Thinking | Seen | RQ1 run (cut = wrong) | B = A | 336 | 9 | 12 | +0.9 | 0.66 | 1 |
| Qwen3-VL-8B-Thinking | Seen | RQ1 run (cut = wrong) | B accuracy | 336 | 7 | 15 | +2.4 | 0.13 | 0.67 |
| Qwen3-VL-8B-Thinking | Unseen | budget 0 | B = A | 668 | 44 | 35 | -1.3 | 0.37 | 1 |
| Qwen3-VL-8B-Thinking | Unseen | budget 0 | B accuracy | 668 | 41 | 58 | +2.5 | 0.11 | 0.64 |
| Qwen3-VL-8B-Thinking | Unseen | budget 128 | B = A | 668 | 36 | 18 | -2.7 | 0.02 | 0.14 |
| Qwen3-VL-8B-Thinking | Unseen | budget 128 | B accuracy | 668 | 22 | 31 | +1.3 | 0.27 | 0.86 |
| Qwen3-VL-8B-Thinking | Unseen | budget 512 | B = A | 668 | 14 | 20 | +0.9 | 0.39 | 1 |
| Qwen3-VL-8B-Thinking | Unseen | budget 512 | B accuracy | 668 | 24 | 12 | -1.8 | 0.065 | 0.46 |
| Qwen3-VL-8B-Thinking | Unseen | budget 2048 | B = A | 668 | 13 | 18 | +0.7 | 0.47 | 1 |
| Qwen3-VL-8B-Thinking | Unseen | budget 2048 | B accuracy | 668 | 20 | 12 | -1.2 | 0.22 | 0.86 |
| Qwen3-VL-8B-Thinking | Unseen | RQ1 run (cut = wrong) | B = A | 668 | 8 | 30 | +3.3 | 0.00047 | 0.0047 |
| Qwen3-VL-8B-Thinking | Unseen | RQ1 run (cut = wrong) | B accuracy | 668 | 12 | 38 | +3.9 | 0.00031 | 0.0031 |
