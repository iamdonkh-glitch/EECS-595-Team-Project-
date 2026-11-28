# RQ1 tables

Files (32): rq1_mimo-rl-2508_adversarial_default_train.jsonl, rq1_mimo-rl-2508_adversarial_default_validation.jsonl, rq1_mimo-rl-2508_adversarial_single_train.jsonl, rq1_mimo-rl-2508_adversarial_single_validation.jsonl, rq1_mimo-rl-2508_default_train.jsonl, rq1_mimo-rl-2508_default_validation.jsonl, rq1_mimo-rl-2508_single_train.jsonl, rq1_mimo-rl-2508_single_validation.jsonl, rq1_mimo-sft-2508_adversarial_default_train.jsonl, rq1_mimo-sft-2508_adversarial_default_validation.jsonl, rq1_mimo-sft-2508_adversarial_single_train.jsonl, rq1_mimo-sft-2508_adversarial_single_validation.jsonl, rq1_mimo-sft-2508_default_train.jsonl, rq1_mimo-sft-2508_default_validation.jsonl, rq1_mimo-sft-2508_single_train.jsonl, rq1_mimo-sft-2508_single_validation.jsonl, rq1_qwen3vl-8b-instruct_adversarial_default_train.jsonl, rq1_qwen3vl-8b-instruct_adversarial_default_validation.jsonl, rq1_qwen3vl-8b-instruct_adversarial_single_train.jsonl, rq1_qwen3vl-8b-instruct_adversarial_single_validation.jsonl, rq1_qwen3vl-8b-instruct_default_train.jsonl, rq1_qwen3vl-8b-instruct_default_validation.jsonl, rq1_qwen3vl-8b-instruct_single_train.jsonl, rq1_qwen3vl-8b-instruct_single_validation.jsonl, rq1_qwen3vl-8b-thinking_adversarial_default_train.jsonl, rq1_qwen3vl-8b-thinking_adversarial_default_validation.jsonl, rq1_qwen3vl-8b-thinking_adversarial_single_train.jsonl, rq1_qwen3vl-8b-thinking_adversarial_single_validation.jsonl, rq1_qwen3vl-8b-thinking_default_train.jsonl, rq1_qwen3vl-8b-thinking_default_validation.jsonl, rq1_qwen3vl-8b-thinking_single_train.jsonl, rq1_qwen3vl-8b-thinking_single_validation.jsonl

## (a) Table 1: per-object accuracy (%)

Tolerant parse is primary, strict (moh) beside it. Accuracy = correct boxes / scored boxes; 95% CI = bootstrap over images. Token-limit rule: every object answered by a call that hit max_tokens is wrong (kept in the denominator). Cut calls = calls at max_tokens; cut rows = rows with at least one; 'tol, trunc dropped' drops those rows. Parse fail = share of boxes with no tolerant label / with a strict label that is not a candidate name (single: raw answer is not exactly a candidate).

| model | subset | probe | split | n img | n obj | cut calls / rows | tolerant [95% CI] | strict [95% CI] | tol, trunc dropped | parse fail tol / strict |
|---|---|---|---|---|---|---|---|---|---|---|
| mimo-rl-2508 | In-the-Wild | default | Seen | 1539 | 7695 | 195 / 195 | 60.6 [59.0, 62.3] | 55.7 [53.9, 57.4] | 69.4 | 12.6 / 19.8 |
| mimo-rl-2508 | In-the-Wild | default | Unseen | 1172 | 5860 | 211 / 211 | 53.3 [51.5, 55.3] | 46.3 [44.2, 48.4] | 65.1 | 17.9 / 29.8 |
| mimo-rl-2508 | In-the-Wild | single | Seen | 1539 | 7695 | 79 / 72 | 69.8 [68.6, 71.0] | 52.9 [51.5, 54.3] | 70.7 | 1.0 / 29.6 |
| mimo-rl-2508 | In-the-Wild | single | Unseen | 1172 | 5860 | 80 / 77 | 64.9 [63.5, 66.3] | 47.0 [45.5, 48.7] | 65.7 | 1.4 / 34.7 |
| mimo-rl-2508 | Homogeneous | default | Seen | 400 | 2000 | 7 / 7 | 87.0 [84.0, 90.0] | 85.2 [81.6, 88.3] | 88.5 | 1.8 / 4.4 |
| mimo-rl-2508 | Homogeneous | default | Unseen | 490 | 2450 | 22 / 22 | 79.8 [76.6, 82.8] | 78.0 [74.6, 81.3] | 83.5 | 5.0 / 7.3 |
| mimo-rl-2508 | Homogeneous | single | Seen | 400 | 2000 | 5 / 3 | 88.2 [85.8, 90.5] | 73.7 [70.5, 76.8] | 88.4 | 0.2 / 20.6 |
| mimo-rl-2508 | Homogeneous | single | Unseen | 490 | 2450 | 16 / 16 | 79.7 [77.0, 82.5] | 64.4 [61.3, 67.5] | 81.6 | 0.7 / 25.9 |
| mimo-rl-2508 | Heterogeneous | default | Seen | 312 | 1560 | 68 / 68 | 48.1 [44.5, 51.8] | 45.4 [41.6, 49.5] | 61.6 | 22.1 / 27.3 |
| mimo-rl-2508 | Heterogeneous | default | Unseen | 246 | 1230 | 57 / 57 | 41.5 [37.7, 45.3] | 35.4 [31.4, 39.4] | 54.0 | 22.8 / 34.9 |
| mimo-rl-2508 | Heterogeneous | single | Seen | 312 | 1560 | 33 / 30 | 61.8 [59.5, 64.2] | 41.7 [39.2, 44.4] | 63.3 | 2.1 / 36.2 |
| mimo-rl-2508 | Heterogeneous | single | Unseen | 246 | 1230 | 23 / 21 | 53.0 [50.5, 55.4] | 32.8 [30.2, 35.5] | 53.8 | 1.9 / 43.4 |
| mimo-rl-2508 | Adversarial | default | Seen | 336 | 1680 | 21 / 21 | 70.2 [66.4, 73.9] | 67.9 [64.2, 71.8] | 74.9 | 6.2 / 10.0 |
| mimo-rl-2508 | Adversarial | default | Unseen | 668 | 3340 | 57 / 57 | 65.1 [62.3, 67.8] | 60.6 [57.8, 63.4] | 71.2 | 8.6 / 15.7 |
| mimo-rl-2508 | Adversarial | single | Seen | 336 | 1680 | 12 / 10 | 77.5 [74.6, 80.3] | 63.9 [60.7, 67.0] | 78.2 | 0.7 / 23.8 |
| mimo-rl-2508 | Adversarial | single | Unseen | 668 | 3340 | 39 / 35 | 68.1 [65.9, 70.2] | 52.2 [49.8, 54.6] | 70.2 | 1.2 / 31.1 |
| mimo-rl-2508 | Adversarial AAAAB | default | Seen | 168 | 840 | 9 / 9 | 71.7 [66.7, 76.7] | 68.8 [63.5, 73.8] | 75.7 | 5.4 / 9.4 |
| mimo-rl-2508 | Adversarial AAAAB | default | Unseen | 334 | 1670 | 35 / 35 | 64.0 [60.3, 68.0] | 59.0 [54.9, 63.1] | 71.4 | 10.6 / 18.3 |
| mimo-rl-2508 | Adversarial AAAAB | single | Seen | 168 | 840 | 5 / 4 | 78.3 [74.2, 82.1] | 64.5 [59.6, 69.2] | 78.9 | 0.6 / 23.5 |
| mimo-rl-2508 | Adversarial AAAAB | single | Unseen | 334 | 1670 | 20 / 18 | 68.7 [65.6, 72.0] | 52.2 [48.6, 55.7] | 70.8 | 1.2 / 31.2 |
| mimo-rl-2508 | Adversarial BAAAA | default | Seen | 168 | 840 | 12 / 12 | 68.8 [63.5, 73.9] | 66.9 [61.2, 72.1] | 74.1 | 7.1 / 10.6 |
| mimo-rl-2508 | Adversarial BAAAA | default | Unseen | 334 | 1670 | 22 / 22 | 66.3 [62.8, 70.0] | 62.2 [58.2, 66.1] | 71.0 | 6.6 / 13.1 |
| mimo-rl-2508 | Adversarial BAAAA | single | Seen | 168 | 840 | 7 / 6 | 76.7 [72.4, 80.5] | 63.3 [58.8, 67.7] | 77.4 | 0.8 / 24.2 |
| mimo-rl-2508 | Adversarial BAAAA | single | Unseen | 334 | 1670 | 19 / 17 | 67.4 [64.0, 70.5] | 52.2 [49.0, 55.6] | 69.7 | 1.1 / 31.1 |
| mimo-sft-2508 | In-the-Wild | default | Seen | 1539 | 7695 | 90 / 90 | 61.0 [59.5, 62.5] | 61.0 [59.6, 62.5] | 64.8 | 5.9 / 6.1 |
| mimo-sft-2508 | In-the-Wild | default | Unseen | 1172 | 5860 | 95 / 95 | 55.2 [53.5, 57.0] | 55.2 [53.4, 56.9] | 60.1 | 8.1 / 8.3 |
| mimo-sft-2508 | In-the-Wild | single | Seen | 1539 | 7695 | 90 / 79 | 68.3 [67.0, 69.5] | 68.2 [67.0, 69.4] | 69.3 | 1.2 / 1.7 |
| mimo-sft-2508 | In-the-Wild | single | Unseen | 1172 | 5860 | 68 / 66 | 62.7 [61.3, 64.2] | 62.7 [61.3, 64.1] | 63.7 | 1.2 / 1.6 |
| mimo-sft-2508 | Homogeneous | default | Seen | 400 | 2000 | 5 / 5 | 85.2 [82.2, 88.2] | 85.2 [82.1, 88.0] | 86.3 | 1.2 / 1.5 |
| mimo-sft-2508 | Homogeneous | default | Unseen | 490 | 2450 | 12 / 12 | 80.9 [78.0, 84.0] | 80.9 [77.8, 83.9] | 83.0 | 2.4 / 2.6 |
| mimo-sft-2508 | Homogeneous | single | Seen | 400 | 2000 | 10 / 10 | 85.1 [82.5, 87.5] | 85.1 [82.5, 87.6] | 85.4 | 0.5 / 0.9 |
| mimo-sft-2508 | Homogeneous | single | Unseen | 490 | 2450 | 10 / 10 | 75.8 [72.8, 78.5] | 75.8 [72.9, 78.8] | 76.4 | 0.4 / 0.7 |
| mimo-sft-2508 | Heterogeneous | default | Seen | 312 | 1560 | 43 / 43 | 49.4 [46.0, 52.8] | 49.4 [46.0, 52.8] | 57.3 | 13.8 / 14.1 |
| mimo-sft-2508 | Heterogeneous | default | Unseen | 246 | 1230 | 30 / 30 | 42.1 [38.9, 45.4] | 42.1 [38.7, 45.5] | 48.0 | 12.2 / 12.4 |
| mimo-sft-2508 | Heterogeneous | single | Seen | 312 | 1560 | 33 / 31 | 59.2 [56.7, 61.7] | 59.2 [56.7, 61.5] | 60.9 | 2.1 / 2.8 |
| mimo-sft-2508 | Heterogeneous | single | Unseen | 246 | 1230 | 21 / 21 | 49.6 [47.1, 52.1] | 49.6 [47.1, 52.1] | 50.3 | 1.7 / 2.4 |
| mimo-sft-2508 | Adversarial | default | Seen | 336 | 1680 | 8 / 8 | 70.8 [67.4, 73.9] | 70.7 [67.3, 73.9] | 72.5 | 2.4 / 2.7 |
| mimo-sft-2508 | Adversarial | default | Unseen | 668 | 3340 | 23 / 23 | 64.4 [61.9, 66.8] | 64.4 [62.0, 66.7] | 66.7 | 3.4 / 3.5 |
| mimo-sft-2508 | Adversarial | single | Seen | 336 | 1680 | 13 / 13 | 73.8 [71.1, 76.6] | 73.8 [71.1, 76.7] | 74.4 | 0.8 / 1.2 |
| mimo-sft-2508 | Adversarial | single | Unseen | 668 | 3340 | 35 / 31 | 64.6 [62.3, 66.9] | 64.6 [62.2, 66.7] | 66.3 | 1.0 / 1.5 |
| mimo-sft-2508 | Adversarial AAAAB | default | Seen | 168 | 840 | 3 / 3 | 72.5 [68.0, 76.7] | 72.4 [68.1, 76.8] | 73.8 | 1.8 / 2.0 |
| mimo-sft-2508 | Adversarial AAAAB | default | Unseen | 334 | 1670 | 13 / 13 | 64.7 [61.3, 68.3] | 64.7 [61.2, 68.3] | 67.4 | 3.9 / 3.9 |
| mimo-sft-2508 | Adversarial AAAAB | single | Seen | 168 | 840 | 8 / 8 | 74.4 [70.6, 78.2] | 74.4 [70.4, 78.3] | 75.4 | 1.0 / 1.4 |
| mimo-sft-2508 | Adversarial AAAAB | single | Unseen | 334 | 1670 | 19 / 17 | 64.9 [61.9, 67.8] | 64.9 [61.6, 68.0] | 66.8 | 1.1 / 1.7 |
| mimo-sft-2508 | Adversarial BAAAA | default | Seen | 168 | 840 | 5 / 5 | 69.0 [64.4, 73.7] | 69.0 [64.2, 73.8] | 71.2 | 3.0 / 3.3 |
| mimo-sft-2508 | Adversarial BAAAA | default | Unseen | 334 | 1670 | 10 / 10 | 64.0 [60.8, 67.4] | 64.0 [60.5, 67.3] | 66.0 | 3.0 / 3.1 |
| mimo-sft-2508 | Adversarial BAAAA | single | Seen | 168 | 840 | 5 / 5 | 73.2 [68.9, 77.1] | 73.2 [68.9, 77.1] | 73.4 | 0.6 / 1.1 |
| mimo-sft-2508 | Adversarial BAAAA | single | Unseen | 334 | 1670 | 16 / 14 | 64.4 [61.1, 67.6] | 64.3 [60.9, 67.5] | 65.8 | 1.0 / 1.3 |
| qwen3vl-8b-instruct | In-the-Wild | default | Seen | 1539 | 7695 | 0 / 0 | 75.5 [74.3, 76.6] | 75.4 [74.2, 76.6] | 75.5 | 0.0 / 0.9 |
| qwen3vl-8b-instruct | In-the-Wild | default | Unseen | 1172 | 5860 | 3 / 3 | 69.3 [67.9, 70.7] | 68.5 [67.1, 70.0] | 69.5 | 0.2 / 2.2 |
| qwen3vl-8b-instruct | In-the-Wild | single | Seen | 1539 | 7695 | 0 / 0 | 75.5 [74.4, 76.7] | 75.5 [74.3, 76.7] | 75.5 | 0.0 / 0.3 |
| qwen3vl-8b-instruct | In-the-Wild | single | Unseen | 1172 | 5860 | 0 / 0 | 69.9 [68.5, 71.3] | 69.9 [68.6, 71.3] | 69.9 | 0.0 / 0.3 |
| qwen3vl-8b-instruct | Homogeneous | default | Seen | 400 | 2000 | 0 / 0 | 93.3 [91.1, 95.5] | 93.3 [91.1, 95.5] | 93.3 | 0.0 / 0.2 |
| qwen3vl-8b-instruct | Homogeneous | default | Unseen | 490 | 2450 | 0 / 0 | 85.2 [82.1, 88.0] | 85.2 [82.3, 88.0] | 85.2 | 0.0 / 0.2 |
| qwen3vl-8b-instruct | Homogeneous | single | Seen | 400 | 2000 | 0 / 0 | 90.7 [88.4, 92.9] | 90.7 [88.4, 92.8] | 90.7 | 0.0 / 0.0 |
| qwen3vl-8b-instruct | Homogeneous | single | Unseen | 490 | 2450 | 0 / 0 | 83.6 [80.7, 86.2] | 83.6 [80.7, 86.4] | 83.6 | 0.0 / 0.0 |
| qwen3vl-8b-instruct | Heterogeneous | default | Seen | 312 | 1560 | 0 / 0 | 69.3 [67.0, 71.5] | 68.8 [66.3, 71.1] | 69.3 | 0.0 / 2.2 |
| qwen3vl-8b-instruct | Heterogeneous | default | Unseen | 246 | 1230 | 1 / 1 | 59.7 [56.7, 62.6] | 59.1 [55.9, 62.1] | 59.9 | 0.3 / 2.3 |
| qwen3vl-8b-instruct | Heterogeneous | single | Seen | 312 | 1560 | 0 / 0 | 69.1 [66.9, 71.4] | 69.1 [66.7, 71.4] | 69.1 | 0.0 / 0.6 |
| qwen3vl-8b-instruct | Heterogeneous | single | Unseen | 246 | 1230 | 0 / 0 | 61.0 [58.2, 63.6] | 61.0 [58.3, 63.4] | 61.0 | 0.0 / 0.2 |
| qwen3vl-8b-instruct | Adversarial | default | Seen | 336 | 1680 | 0 / 0 | 80.2 [77.4, 83.0] | 79.9 [77.0, 82.7] | 80.2 | 0.0 / 0.7 |
| qwen3vl-8b-instruct | Adversarial | default | Unseen | 668 | 3340 | 0 / 0 | 73.2 [70.9, 75.5] | 72.9 [70.6, 75.2] | 73.2 | 0.0 / 0.8 |
| qwen3vl-8b-instruct | Adversarial | single | Seen | 336 | 1680 | 0 / 0 | 78.3 [75.4, 81.1] | 78.3 [75.5, 81.1] | 78.3 | 0.0 / 0.0 |
| qwen3vl-8b-instruct | Adversarial | single | Unseen | 668 | 3340 | 0 / 0 | 73.4 [71.2, 75.7] | 73.4 [71.0, 75.6] | 73.4 | 0.0 / 0.2 |
| qwen3vl-8b-instruct | Adversarial AAAAB | default | Seen | 168 | 840 | 0 / 0 | 80.7 [76.9, 84.5] | 80.7 [76.9, 84.4] | 80.7 | 0.0 / 0.1 |
| qwen3vl-8b-instruct | Adversarial AAAAB | default | Unseen | 334 | 1670 | 0 / 0 | 73.0 [69.8, 76.1] | 73.0 [69.8, 76.0] | 73.0 | 0.0 / 0.7 |
| qwen3vl-8b-instruct | Adversarial AAAAB | single | Seen | 168 | 840 | 0 / 0 | 78.6 [74.4, 82.3] | 78.6 [74.6, 82.3] | 78.6 | 0.0 / 0.0 |
| qwen3vl-8b-instruct | Adversarial AAAAB | single | Unseen | 334 | 1670 | 0 / 0 | 73.9 [70.7, 77.1] | 73.9 [70.8, 77.0] | 73.9 | 0.0 / 0.3 |
| qwen3vl-8b-instruct | Adversarial BAAAA | default | Seen | 168 | 840 | 0 / 0 | 79.6 [75.5, 83.8] | 79.2 [74.8, 83.1] | 79.6 | 0.0 / 1.2 |
| qwen3vl-8b-instruct | Adversarial BAAAA | default | Unseen | 334 | 1670 | 0 / 0 | 73.4 [70.0, 76.6] | 72.8 [69.5, 76.0] | 73.4 | 0.0 / 1.0 |
| qwen3vl-8b-instruct | Adversarial BAAAA | single | Seen | 168 | 840 | 0 / 0 | 78.1 [73.9, 81.9] | 78.1 [74.0, 82.1] | 78.1 | 0.0 / 0.0 |
| qwen3vl-8b-instruct | Adversarial BAAAA | single | Unseen | 334 | 1670 | 0 / 0 | 72.9 [69.7, 76.2] | 72.9 [69.7, 76.3] | 72.9 | 0.0 / 0.2 |
| qwen3vl-8b-thinking | In-the-Wild | default | Seen | 1539 | 7695 | 206 / 206 | 62.6 [60.9, 64.2] | 62.6 [61.0, 64.2] | 72.3 | 13.4 / 13.4 |
| qwen3vl-8b-thinking | In-the-Wild | default | Unseen | 1172 | 5860 | 209 / 209 | 53.3 [51.2, 55.3] | 53.3 [51.3, 55.2] | 64.9 | 17.8 / 17.9 |
| qwen3vl-8b-thinking | In-the-Wild | single | Seen | 1539 | 7695 | 105 / 96 | 70.6 [69.4, 71.7] | 70.6 [69.4, 71.7] | 71.8 | 1.4 / 1.4 |
| qwen3vl-8b-thinking | In-the-Wild | single | Unseen | 1172 | 5860 | 92 / 86 | 65.1 [63.6, 66.5] | 65.1 [63.6, 66.5] | 66.1 | 1.6 / 1.6 |
| qwen3vl-8b-thinking | Homogeneous | default | Seen | 400 | 2000 | 9 / 9 | 89.9 [87.1, 92.5] | 89.9 [87.0, 92.7] | 92.0 | 2.2 / 2.2 |
| qwen3vl-8b-thinking | Homogeneous | default | Unseen | 490 | 2450 | 30 / 30 | 79.4 [76.0, 82.7] | 79.4 [75.9, 82.7] | 84.6 | 6.1 / 6.1 |
| qwen3vl-8b-thinking | Homogeneous | single | Seen | 400 | 2000 | 11 / 10 | 88.2 [85.8, 90.5] | 88.2 [85.8, 90.7] | 88.9 | 0.5 / 0.5 |
| qwen3vl-8b-thinking | Homogeneous | single | Unseen | 490 | 2450 | 21 / 19 | 80.4 [77.4, 83.2] | 80.4 [77.5, 83.4] | 82.0 | 0.9 / 0.9 |
| qwen3vl-8b-thinking | Heterogeneous | default | Seen | 312 | 1560 | 75 / 75 | 51.3 [47.6, 55.2] | 51.3 [47.5, 55.1] | 67.6 | 24.0 / 24.2 |
| qwen3vl-8b-thinking | Heterogeneous | default | Unseen | 246 | 1230 | 50 / 50 | 42.9 [39.2, 46.6] | 42.9 [39.1, 46.7] | 53.9 | 20.3 / 20.7 |
| qwen3vl-8b-thinking | Heterogeneous | single | Seen | 312 | 1560 | 49 / 44 | 65.1 [62.8, 67.3] | 65.1 [62.8, 67.4] | 66.8 | 3.1 / 3.1 |
| qwen3vl-8b-thinking | Heterogeneous | single | Unseen | 246 | 1230 | 22 / 21 | 53.7 [50.8, 56.4] | 53.7 [50.9, 56.4] | 55.3 | 1.8 / 2.0 |
| qwen3vl-8b-thinking | Adversarial | default | Seen | 336 | 1680 | 23 / 23 | 70.7 [67.0, 74.2] | 70.7 [66.9, 74.3] | 75.9 | 6.8 / 6.9 |
| qwen3vl-8b-thinking | Adversarial | default | Unseen | 668 | 3340 | 70 / 70 | 64.6 [61.8, 67.3] | 64.6 [61.8, 67.5] | 72.2 | 10.5 / 10.5 |
| qwen3vl-8b-thinking | Adversarial | single | Seen | 336 | 1680 | 13 / 12 | 73.7 [70.6, 76.7] | 73.7 [70.6, 76.5] | 74.1 | 0.8 / 0.8 |
| qwen3vl-8b-thinking | Adversarial | single | Unseen | 668 | 3340 | 38 / 34 | 68.9 [66.5, 71.3] | 68.9 [66.6, 71.1] | 70.8 | 1.1 / 1.1 |
| qwen3vl-8b-thinking | Adversarial AAAAB | default | Seen | 168 | 840 | 10 / 10 | 72.0 [67.3, 77.0] | 72.0 [66.8, 77.1] | 76.6 | 6.0 / 6.1 |
| qwen3vl-8b-thinking | Adversarial AAAAB | default | Unseen | 334 | 1670 | 38 / 38 | 63.6 [59.3, 67.7] | 63.6 [59.6, 67.5] | 71.8 | 11.4 / 11.4 |
| qwen3vl-8b-thinking | Adversarial AAAAB | single | Seen | 168 | 840 | 5 / 4 | 73.5 [68.9, 77.6] | 73.5 [69.2, 77.9] | 73.9 | 0.6 / 0.7 |
| qwen3vl-8b-thinking | Adversarial AAAAB | single | Unseen | 334 | 1670 | 17 / 15 | 69.0 [65.6, 72.4] | 69.0 [65.6, 72.3] | 70.6 | 1.0 / 1.0 |
| qwen3vl-8b-thinking | Adversarial BAAAA | default | Seen | 168 | 840 | 13 / 13 | 69.4 [63.7, 74.5] | 69.4 [64.2, 74.5] | 75.2 | 7.7 / 7.7 |
| qwen3vl-8b-thinking | Adversarial BAAAA | default | Unseen | 334 | 1670 | 32 / 32 | 65.6 [61.6, 69.3] | 65.6 [61.8, 69.4] | 72.6 | 9.6 / 9.6 |
| qwen3vl-8b-thinking | Adversarial BAAAA | single | Seen | 168 | 840 | 8 / 8 | 73.9 [69.8, 78.0] | 73.9 [69.9, 78.1] | 74.4 | 1.0 / 1.0 |
| qwen3vl-8b-thinking | Adversarial BAAAA | single | Unseen | 334 | 1670 | 21 / 19 | 68.7 [65.3, 71.9] | 68.7 [65.3, 72.1] | 70.9 | 1.3 / 1.3 |

## (b) Paired tests on the same images

### single (x) vs default (y), each model

Paired unit: the box (image x box position) on the same image, images matched on (split, subset, entry_idx, image_id). McNemar = exact two-sided test on discordant boxes (b = right only under x, c = right only under y; it treats the 5 boxes of an image as independent). CI = paired bootstrap over images of the per-image accuracy difference. diff = y - x in points. Holm family = all rows of this table, separately per parser.

| comparison | subset | probe | split | n img | tolerant x -> y | diff [95% CI] | b / c | p | Holm p | strict diff [95% CI] | strict p (Holm) | tol diff, trunc dropped (n img) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mimo-rl-2508: single -> default | In-the-Wild | - | Seen | 1539 | 69.8 -> 60.6 | -9.1 [-10.4, -7.8] | 1098 / 395 | 1.1e-76 | 3.4e-75 | +2.8 [+1.1, +4.6] | 5.2e-06 (9.3e-05) | -2.3 (1308) |
| mimo-rl-2508: single -> default | In-the-Wild | - | Unseen | 1172 | 64.9 -> 53.3 | -11.6 [-13.2, -9.8] | 1032 / 353 | 2.4e-77 | 7.3e-76 | -0.7 [-2.8, +1.3] | 0.363 (1) | -1.9 (920) |
| mimo-rl-2508: single -> default | Homogeneous | - | Seen | 400 | 88.2 -> 87.0 | -1.2 [-3.2, +0.7] | 89 / 65 | 0.0635 | 0.635 | +11.4 [+8.3, +14.5] | 1.3e-31 (3.3e-30) | +0.1 (391) |
| mimo-rl-2508: single -> default | Homogeneous | - | Unseen | 490 | 79.7 -> 79.8 | +0.1 [-1.8, +2.0] | 133 / 135 | 0.951 | 1 | +13.6 [+10.9, +16.3] | 3.6e-47 (1.1e-45) | +2.2 (459) |
| mimo-rl-2508: single -> default | Heterogeneous | - | Seen | 312 | 61.8 -> 48.1 | -13.7 [-16.9, -10.5] | 291 / 78 | 5.2e-30 | 1.3e-28 | +3.7 [+0.1, +7.5] | 0.0104 (0.119) | -2.1 (234) |
| mimo-rl-2508: single -> default | Heterogeneous | - | Unseen | 246 | 53.0 -> 41.5 | -11.5 [-14.8, -8.2] | 203 / 61 | 5.3e-19 | 1.3e-17 | +2.5 [-1.5, +6.6] | 0.105 (0.799) | -0.9 (181) |
| mimo-rl-2508: single -> default | Adversarial | - | Seen | 336 | 77.5 -> 70.2 | -7.3 [-10.2, -4.5] | 191 / 69 | 2.0e-14 | 4.3e-13 | +3.9 [+0.4, +7.5] | 0.00141 (0.0211) | -3.5 (310) |
| mimo-rl-2508: single -> default | Adversarial | - | Unseen | 668 | 68.1 -> 65.1 | -2.9 [-5.0, -0.9] | 340 / 243 | 6.8e-05 | 0.00108 | +8.4 [+5.7, +10.8] | 1.1e-20 (2.7e-19) | +2.0 (588) |
| mimo-sft-2508: single -> default | In-the-Wild | - | Seen | 1539 | 68.3 -> 61.0 | -7.2 [-8.5, -6.0] | 1092 / 535 | 4.6e-44 | 1.3e-42 | -7.2 [-8.4, -6.0] | 2.1e-43 (6.2e-42) | -4.5 (1402) |
| mimo-sft-2508: single -> default | In-the-Wild | - | Unseen | 1172 | 62.7 -> 55.2 | -7.5 [-9.1, -5.9] | 930 / 488 | 3.5e-32 | 9.2e-31 | -7.6 [-9.1, -6.1] | 2.7e-32 (7.3e-31) | -3.4 (1035) |
| mimo-sft-2508: single -> default | Homogeneous | - | Seen | 400 | 85.1 -> 85.2 | +0.1 [-2.2, +2.3] | 129 / 132 | 0.902 | 1 | +0.1 [-2.2, +2.4] | 0.902 (1) | +0.7 (385) |
| mimo-sft-2508: single -> default | Homogeneous | - | Unseen | 490 | 75.8 -> 80.9 | +5.1 [+3.0, +7.2] | 113 / 238 | 2.2e-11 | 4.5e-10 | +5.1 [+3.0, +7.1] | 2.2e-11 (4.9e-10) | +6.4 (471) |
| mimo-sft-2508: single -> default | Heterogeneous | - | Seen | 312 | 59.2 -> 49.4 | -9.8 [-12.9, -6.9] | 254 / 101 | 2.5e-16 | 5.4e-15 | -9.7 [-12.9, -6.7] | 3.5e-16 (8.1e-15) | -3.0 (250) |
| mimo-sft-2508: single -> default | Heterogeneous | - | Unseen | 246 | 49.6 -> 42.1 | -7.5 [-10.5, -4.5] | 165 / 73 | 2.3e-09 | 4.2e-08 | -7.5 [-10.7, -4.5] | 2.3e-09 (4.7e-08) | -2.8 (200) |
| mimo-sft-2508: single -> default | Adversarial | - | Seen | 336 | 73.8 -> 70.8 | -3.0 [-5.5, -0.5] | 169 / 118 | 0.0031 | 0.0402 | -3.1 [-5.5, -0.8] | 0.00259 (0.0337) | -1.9 (315) |
| mimo-sft-2508: single -> default | Adversarial | - | Unseen | 668 | 64.6 -> 64.4 | -0.2 [-2.0, +1.6] | 334 / 326 | 0.785 | 1 | -0.2 [-2.1, +1.6] | 0.816 (1) | +1.0 (623) |
| qwen3vl-8b-instruct: single -> default | In-the-Wild | - | Seen | 1539 | 75.5 -> 75.5 | -0.1 [-0.7, +0.6] | 314 / 309 | 0.873 | 1 | -0.1 [-0.8, +0.6] | 0.841 (1) | -0.1 (1539) |
| qwen3vl-8b-instruct: single -> default | In-the-Wild | - | Unseen | 1172 | 69.9 -> 69.3 | -0.6 [-1.4, +0.2] | 269 / 233 | 0.118 | 0.945 | -1.4 [-2.3, -0.5] | 5.0e-04 (0.00806) | -0.5 (1169) |
| qwen3vl-8b-instruct: single -> default | Homogeneous | - | Seen | 400 | 90.7 -> 93.4 | +2.6 [+1.4, +4.1] | 16 / 69 | 5.2e-09 | 8.9e-08 | +2.6 [+1.3, +4.0] | 5.2e-09 (1.0e-07) | +2.6 (400) |
| qwen3vl-8b-instruct: single -> default | Homogeneous | - | Unseen | 490 | 83.6 -> 85.2 | +1.6 [+0.7, +2.7] | 30 / 70 | 7.9e-05 | 0.00118 | +1.6 [+0.6, +2.7] | 7.9e-05 (0.00133) | +1.6 (490) |
| qwen3vl-8b-instruct: single -> default | Heterogeneous | - | Seen | 312 | 69.1 -> 69.3 | +0.2 [-1.3, +1.9] | 69 / 72 | 0.866 | 1 | -0.3 [-2.1, +1.3] | 0.742 (1) | +0.2 (312) |
| qwen3vl-8b-instruct: single -> default | Heterogeneous | - | Unseen | 246 | 61.0 -> 59.7 | -1.3 [-3.0, +0.2] | 72 / 56 | 0.185 | 1 | -1.9 [-3.8, -0.2] | 0.0579 (0.521) | -1.2 (245) |
| qwen3vl-8b-instruct: single -> default | Adversarial | - | Seen | 336 | 78.3 -> 80.2 | +1.8 [+0.2, +3.6] | 47 / 78 | 0.00705 | 0.0846 | +1.6 [-0.1, +3.3] | 0.0217 (0.217) | +1.8 (336) |
| qwen3vl-8b-instruct: single -> default | Adversarial | - | Unseen | 668 | 73.4 -> 73.2 | -0.2 [-1.4, +0.9] | 131 / 123 | 0.661 | 1 | -0.5 [-1.8, +0.7] | 0.324 (1) | -0.2 (668) |
| qwen3vl-8b-thinking: single -> default | In-the-Wild | - | Seen | 1539 | 70.6 -> 62.6 | -7.9 [-9.3, -6.6] | 990 / 380 | 6.2e-63 | 1.8e-61 | -7.9 [-9.2, -6.6] | 6.2e-63 (1.9e-61) | -0.5 (1290) |
| qwen3vl-8b-thinking: single -> default | In-the-Wild | - | Unseen | 1172 | 65.1 -> 53.3 | -11.8 [-13.4, -10.1] | 970 / 277 | 2.0e-90 | 6.5e-89 | -11.8 [-13.6, -10.1] | 1.3e-90 (4.2e-89) | -1.4 (925) |
| qwen3vl-8b-thinking: single -> default | Homogeneous | - | Seen | 400 | 88.2 -> 89.9 | +1.6 [-0.3, +3.6] | 61 / 94 | 0.00993 | 0.109 | +1.6 [-0.3, +3.5] | 0.00993 (0.119) | +2.8 (384) |
| qwen3vl-8b-thinking: single -> default | Homogeneous | - | Unseen | 490 | 80.4 -> 79.4 | -1.0 [-2.9, +0.9] | 118 / 93 | 0.0983 | 0.884 | -1.0 [-2.9, +0.9] | 0.0999 (0.799) | +1.7 (447) |
| qwen3vl-8b-thinking: single -> default | Heterogeneous | - | Seen | 312 | 65.1 -> 51.3 | -13.7 [-17.2, -10.3] | 276 / 62 | 2.3e-33 | 6.3e-32 | -13.7 [-17.1, -10.3] | 2.3e-33 (6.5e-32) | +0.5 (221) |
| qwen3vl-8b-thinking: single -> default | Heterogeneous | - | Unseen | 246 | 53.7 -> 42.9 | -10.7 [-14.1, -7.5] | 186 / 54 | 3.6e-18 | 8.4e-17 | -10.7 [-13.9, -7.5] | 3.6e-18 (8.7e-17) | -0.8 (185) |
| qwen3vl-8b-thinking: single -> default | Adversarial | - | Seen | 336 | 73.7 -> 70.7 | -3.0 [-5.4, -0.5] | 144 / 94 | 0.00144 | 0.0202 | -3.0 [-5.5, -0.7] | 0.00144 (0.0211) | +0.8 (308) |
| qwen3vl-8b-thinking: single -> default | Adversarial | - | Unseen | 668 | 68.9 -> 64.6 | -4.3 [-6.0, -2.5] | 298 / 156 | 2.5e-11 | 4.8e-10 | -4.3 [-6.2, -2.4] | 2.5e-11 (5.3e-10) | +1.2 (584) |

### mimo-sft-2508 (x) vs mimo-rl-2508 (y)

Paired unit: the box (image x box position) on the same image, images matched on (split, subset, entry_idx, image_id). McNemar = exact two-sided test on discordant boxes (b = right only under x, c = right only under y; it treats the 5 boxes of an image as independent). CI = paired bootstrap over images of the per-image accuracy difference. diff = y - x in points. Holm family = all rows of this table, separately per parser.

| comparison | subset | probe | split | n img | tolerant x -> y | diff [95% CI] | b / c | p | Holm p | strict diff [95% CI] | strict p (Holm) | tol diff, trunc dropped (n img) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 -> mimo-rl-2508 | In-the-Wild | default | Seen | 1539 | 61.0 -> 60.6 | -0.4 [-1.8, +1.0] | 797 / 767 | 0.463 | 1 | -5.3 [-6.9, -3.7] | 1.1e-22 (8.6e-22) | +3.4 (1299) |
| mimo-sft-2508 -> mimo-rl-2508 | In-the-Wild | default | Unseen | 1172 | 55.2 -> 53.3 | -1.9 [-3.6, -0.1] | 702 / 593 | 0.00268 | 0.0241 | -8.8 [-10.8, -7.0] | 4.1e-42 (5.0e-41) | +3.6 (917) |
| mimo-sft-2508 -> mimo-rl-2508 | In-the-Wild | single | Seen | 1539 | 68.3 -> 69.8 | +1.5 [+0.6, +2.4] | 485 / 601 | 4.8e-04 | 0.00526 | -15.3 [-16.5, -14.2] | 3.1e-175 (4.9e-174) | +1.3 (1415) |
| mimo-sft-2508 -> mimo-rl-2508 | In-the-Wild | single | Unseen | 1172 | 62.7 -> 64.9 | +2.2 [+1.2, +3.2] | 365 / 493 | 1.4e-05 | 1.7e-04 | -15.7 [-17.1, -14.4] | 8.5e-140 (1.3e-138) | +2.0 (1050) |
| mimo-sft-2508 -> mimo-rl-2508 | Homogeneous | default | Seen | 400 | 85.2 -> 87.0 | +1.7 [-0.7, +4.2] | 81 / 116 | 0.0152 | 0.106 | -0.1 [-2.8, +2.5] | 0.947 (0.947) | +2.3 (389) |
| mimo-sft-2508 -> mimo-rl-2508 | Homogeneous | default | Unseen | 490 | 80.9 -> 79.8 | -1.2 [-3.2, +0.9] | 137 / 108 | 0.0734 | 0.441 | -2.9 [-5.3, -0.8] | 1.6e-05 (6.5e-05) | -0.2 (461) |
| mimo-sft-2508 -> mimo-rl-2508 | Homogeneous | single | Seen | 400 | 85.1 -> 88.2 | +3.1 [+1.7, +4.6] | 63 / 125 | 7.2e-06 | 9.4e-05 | -11.4 [-14.1, -8.8] | 4.3e-31 (3.9e-30) | +2.9 (387) |
| mimo-sft-2508 -> mimo-rl-2508 | Homogeneous | single | Unseen | 490 | 75.8 -> 79.7 | +3.8 [+2.2, +5.5] | 104 / 198 | 6.9e-08 | 1.1e-06 | -11.4 [-13.8, -9.2] | 1.0e-35 (1.1e-34) | +4.1 (469) |
| mimo-sft-2508 -> mimo-rl-2508 | Heterogeneous | default | Seen | 312 | 49.4 -> 48.1 | -1.3 [-4.9, +2.4] | 195 / 175 | 0.323 | 1 | -4.0 [-7.6, -0.3] | 0.00155 (0.00464) | +3.3 (223) |
| mimo-sft-2508 -> mimo-rl-2508 | Heterogeneous | default | Unseen | 246 | 42.1 -> 41.5 | -0.7 [-4.3, +3.3] | 152 / 144 | 0.684 | 1 | -6.7 [-10.9, -2.7] | 3.1e-06 (1.6e-05) | +6.0 (172) |
| mimo-sft-2508 -> mimo-rl-2508 | Heterogeneous | single | Seen | 312 | 59.2 -> 61.8 | +2.6 [+0.6, +4.5] | 94 / 134 | 0.00965 | 0.0772 | -17.4 [-19.9, -14.9] | 1.4e-44 (1.8e-43) | +2.2 (263) |
| mimo-sft-2508 -> mimo-rl-2508 | Heterogeneous | single | Unseen | 246 | 49.6 -> 53.0 | +3.4 [+1.2, +5.4] | 63 / 105 | 0.00148 | 0.0148 | -16.7 [-19.4, -13.9] | 3.2e-34 (3.2e-33) | +3.9 (211) |
| mimo-sft-2508 -> mimo-rl-2508 | Adversarial | default | Seen | 336 | 70.8 -> 70.2 | -0.5 [-3.6, +2.4] | 137 / 128 | 0.623 | 1 | -2.9 [-5.9, +0.2] | 0.00586 (0.0117) | +2.0 (309) |
| mimo-sft-2508 -> mimo-rl-2508 | Adversarial | default | Unseen | 668 | 64.4 -> 65.1 | +0.8 [-1.3, +2.7] | 265 / 291 | 0.289 | 1 | -3.8 [-6.0, -1.7] | 2.4e-07 (1.4e-06) | +4.6 (597) |
| mimo-sft-2508 -> mimo-rl-2508 | Adversarial | single | Seen | 336 | 73.8 -> 77.5 | +3.7 [+2.1, +5.2] | 58 / 120 | 3.9e-06 | 5.5e-05 | -9.9 [-12.3, -7.6] | 4.9e-22 (3.4e-21) | +4.0 (317) |
| mimo-sft-2508 -> mimo-rl-2508 | Adversarial | single | Unseen | 668 | 64.6 -> 68.1 | +3.4 [+2.0, +4.8] | 184 / 299 | 1.9e-07 | 2.8e-06 | -12.4 [-14.3, -10.4] | 2.8e-50 (3.9e-49) | +3.5 (620) |

### qwen3vl-8b-instruct (x) vs qwen3vl-8b-thinking (y)

Paired unit: the box (image x box position) on the same image, images matched on (split, subset, entry_idx, image_id). McNemar = exact two-sided test on discordant boxes (b = right only under x, c = right only under y; it treats the 5 boxes of an image as independent). CI = paired bootstrap over images of the per-image accuracy difference. diff = y - x in points. Holm family = all rows of this table, separately per parser.

| comparison | subset | probe | split | n img | tolerant x -> y | diff [95% CI] | b / c | p | Holm p | strict diff [95% CI] | strict p (Holm) | tol diff, trunc dropped (n img) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | In-the-Wild | default | Seen | 1539 | 75.5 -> 62.6 | -12.8 [-14.3, -11.3] | 1302 / 315 | 2.2e-142 | 3.3e-141 | -12.8 [-14.3, -11.4] | 3.6e-142 (5.7e-141) | -4.0 (1333) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | In-the-Wild | default | Unseen | 1172 | 69.3 -> 53.3 | -16.0 [-17.8, -14.3] | 1159 / 220 | 3.9e-154 | 6.3e-153 | -15.3 [-17.2, -13.5] | 4.8e-136 (7.2e-135) | -5.2 (961) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | In-the-Wild | single | Seen | 1539 | 75.5 -> 70.6 | -5.0 [-5.9, -4.0] | 778 / 396 | 3.2e-29 | 3.6e-28 | -5.0 [-5.9, -4.1] | 3.2e-29 (3.6e-28) | -4.2 (1443) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | In-the-Wild | single | Unseen | 1172 | 69.9 -> 65.1 | -4.8 [-5.8, -3.8] | 566 / 284 | 2.3e-22 | 1.8e-21 | -4.8 [-5.8, -3.8] | 2.3e-22 (1.8e-21) | -4.4 (1086) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | Homogeneous | default | Seen | 400 | 93.4 -> 89.9 | -3.5 [-5.6, -1.4] | 99 / 30 | 8.4e-10 | 5.0e-09 | -3.5 [-5.6, -1.4] | 8.4e-10 (5.0e-09) | -1.5 (391) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | Homogeneous | default | Unseen | 490 | 85.2 -> 79.4 | -5.8 [-7.9, -3.8] | 174 / 33 | 2.5e-24 | 2.5e-23 | -5.8 [-7.9, -3.9] | 4.6e-24 (4.6e-23) | -2.7 (460) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | Homogeneous | single | Seen | 400 | 90.7 -> 88.2 | -2.4 [-4.2, -0.8] | 98 / 49 | 6.5e-05 | 1.3e-04 | -2.4 [-4.2, -0.7] | 6.5e-05 (1.3e-04) | -1.8 (390) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | Homogeneous | single | Unseen | 490 | 83.6 -> 80.4 | -3.1 [-4.6, -1.6] | 138 / 62 | 8.0e-08 | 3.2e-07 | -3.1 [-4.6, -1.6] | 8.0e-08 (3.2e-07) | -2.9 (471) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | Heterogeneous | default | Seen | 312 | 69.3 -> 51.3 | -17.9 [-21.4, -14.5] | 357 / 77 | 3.7e-44 | 5.2e-43 | -17.4 [-21.2, -13.8] | 9.1e-42 (1.3e-40) | -2.8 (237) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | Heterogeneous | default | Unseen | 246 | 59.7 -> 42.9 | -16.7 [-20.2, -13.4] | 254 / 48 | 5.2e-35 | 6.2e-34 | -16.2 [-19.8, -12.6] | 1.1e-32 (1.4e-31) | -7.1 (195) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | Heterogeneous | single | Seen | 312 | 69.1 -> 65.1 | -4.0 [-6.1, -2.0] | 164 / 101 | 1.3e-04 | 1.3e-04 | -4.0 [-6.0, -2.1] | 1.3e-04 (1.3e-04) | -2.7 (268) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | Heterogeneous | single | Unseen | 246 | 61.0 -> 53.7 | -7.3 [-9.6, -5.0] | 155 / 65 | 1.2e-09 | 5.8e-09 | -7.3 [-9.5, -5.0] | 1.2e-09 (5.8e-09) | -5.9 (225) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | Adversarial | default | Seen | 336 | 80.2 -> 70.7 | -9.5 [-12.5, -6.4] | 210 / 51 | 4.3e-24 | 3.9e-23 | -9.2 [-12.3, -6.1] | 1.6e-22 (1.5e-21) | -4.9 (313) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | Adversarial | default | Unseen | 668 | 73.2 -> 64.6 | -8.6 [-10.6, -6.7] | 392 / 106 | 1.4e-39 | 1.8e-38 | -8.3 [-10.5, -6.4] | 1.6e-36 (2.0e-35) | -2.5 (598) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | Adversarial | single | Seen | 336 | 78.3 -> 73.7 | -4.6 [-6.5, -2.8] | 146 / 68 | 1.0e-07 | 3.2e-07 | -4.6 [-6.5, -2.8] | 1.0e-07 (3.2e-07) | -4.2 (324) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | Adversarial | single | Unseen | 668 | 73.4 -> 68.9 | -4.6 [-5.9, -3.3] | 256 / 104 | 6.4e-16 | 4.5e-15 | -4.6 [-5.8, -3.4] | 6.4e-16 (4.5e-15) | -4.1 (634) |

## (c) Accuracy by box position (%), tolerant (strict)

| model | subset | probe | split | n img | box 1 | box 2 | box 3 | box 4 | box 5 |
|---|---|---|---|---|---|---|---|---|---|
| mimo-rl-2508 | Adversarial AAAAB | default | Seen | 168 | 76.2 (72.6) | 73.2 (70.8) | 75.6 (73.2) | 76.8 (75.0) | 56.5 (52.4) |
| mimo-rl-2508 | Adversarial BAAAA | default | Seen | 168 | 51.8 (51.2) | 73.8 (72.0) | 72.0 (70.2) | 72.6 (71.4) | 73.8 (69.6) |
| mimo-rl-2508 | Heterogeneous | default | Seen | 312 | 50.6 (47.8) | 47.1 (45.8) | 43.6 (42.0) | 50.6 (47.8) | 48.7 (43.6) |
| mimo-rl-2508 | Homogeneous | default | Seen | 400 | 87.0 (86.2) | 85.2 (83.8) | 87.5 (86.0) | 88.2 (86.0) | 87.0 (83.8) |
| mimo-rl-2508 | In-the-Wild | default | Seen | 1539 | 59.7 (55.6) | 60.1 (56.3) | 60.9 (56.7) | 62.0 (57.9) | 60.5 (51.9) |
| mimo-rl-2508 | Adversarial AAAAB | default | Unseen | 334 | 68.3 (62.6) | 68.9 (65.9) | 71.6 (67.7) | 68.9 (65.6) | 42.2 (33.2) |
| mimo-rl-2508 | Adversarial BAAAA | default | Unseen | 334 | 44.6 (41.3) | 70.1 (67.7) | 73.1 (70.1) | 73.1 (69.8) | 71.0 (62.0) |
| mimo-rl-2508 | Heterogeneous | default | Unseen | 246 | 44.7 (37.8) | 42.3 (36.6) | 39.0 (35.0) | 44.7 (37.0) | 36.6 (30.5) |
| mimo-rl-2508 | Homogeneous | default | Unseen | 490 | 79.2 (77.8) | 79.6 (79.2) | 80.0 (79.0) | 79.6 (79.2) | 80.4 (74.9) |
| mimo-rl-2508 | In-the-Wild | default | Unseen | 1172 | 54.2 (48.4) | 54.2 (48.1) | 51.5 (45.6) | 53.3 (47.5) | 53.6 (42.1) |
| mimo-rl-2508 | Adversarial AAAAB | single | Seen | 168 | 82.1 (66.7) | 79.2 (66.1) | 81.0 (73.2) | 85.7 (72.6) | 63.7 (44.0) |
| mimo-rl-2508 | Adversarial BAAAA | single | Seen | 168 | 58.9 (46.4) | 82.1 (70.2) | 78.6 (61.9) | 79.8 (69.6) | 83.9 (68.5) |
| mimo-rl-2508 | Heterogeneous | single | Seen | 312 | 63.8 (44.2) | 60.3 (41.7) | 56.1 (40.4) | 62.5 (38.5) | 66.3 (43.9) |
| mimo-rl-2508 | Homogeneous | single | Seen | 400 | 89.0 (73.0) | 87.2 (73.8) | 90.2 (76.8) | 89.5 (73.2) | 85.0 (71.8) |
| mimo-rl-2508 | In-the-Wild | single | Seen | 1539 | 68.1 (50.9) | 70.7 (53.9) | 69.4 (53.9) | 70.9 (52.4) | 69.8 (53.2) |
| mimo-rl-2508 | Adversarial AAAAB | single | Unseen | 334 | 72.8 (56.9) | 71.3 (57.2) | 71.9 (54.2) | 70.7 (55.4) | 57.2 (37.4) |
| mimo-rl-2508 | Adversarial BAAAA | single | Unseen | 334 | 54.2 (36.5) | 71.9 (56.0) | 73.1 (58.4) | 68.9 (54.8) | 68.9 (55.4) |
| mimo-rl-2508 | Heterogeneous | single | Unseen | 246 | 56.5 (36.2) | 54.9 (35.4) | 49.6 (30.5) | 54.5 (30.9) | 49.6 (31.3) |
| mimo-rl-2508 | Homogeneous | single | Unseen | 490 | 80.6 (66.7) | 81.4 (65.5) | 79.6 (63.1) | 78.6 (64.5) | 78.2 (62.4) |
| mimo-rl-2508 | In-the-Wild | single | Unseen | 1172 | 65.8 (47.4) | 66.3 (48.4) | 63.6 (45.2) | 63.0 (46.2) | 66.0 (48.0) |
| mimo-sft-2508 | Adversarial AAAAB | default | Seen | 168 | 75.6 (75.0) | 76.2 (76.2) | 78.0 (78.0) | 82.7 (82.7) | 50.0 (50.0) |
| mimo-sft-2508 | Adversarial BAAAA | default | Seen | 168 | 53.0 (53.0) | 76.8 (76.8) | 70.2 (70.2) | 72.0 (72.0) | 73.2 (73.2) |
| mimo-sft-2508 | Heterogeneous | default | Seen | 312 | 48.1 (48.1) | 50.0 (50.0) | 46.2 (46.2) | 52.6 (52.6) | 50.3 (50.3) |
| mimo-sft-2508 | Homogeneous | default | Seen | 400 | 85.2 (85.0) | 84.8 (84.8) | 85.5 (85.5) | 85.8 (86.0) | 85.0 (85.0) |
| mimo-sft-2508 | In-the-Wild | default | Seen | 1539 | 60.2 (60.2) | 59.5 (59.5) | 61.1 (61.1) | 63.9 (63.9) | 60.5 (60.4) |
| mimo-sft-2508 | Adversarial AAAAB | default | Unseen | 334 | 68.6 (68.6) | 71.0 (70.7) | 70.1 (70.1) | 73.4 (73.7) | 40.7 (40.7) |
| mimo-sft-2508 | Adversarial BAAAA | default | Unseen | 334 | 43.4 (43.4) | 69.8 (69.8) | 69.5 (69.5) | 71.9 (71.9) | 65.6 (65.6) |
| mimo-sft-2508 | Heterogeneous | default | Unseen | 246 | 45.1 (45.1) | 41.1 (41.1) | 39.0 (39.0) | 45.9 (45.9) | 39.4 (39.4) |
| mimo-sft-2508 | Homogeneous | default | Unseen | 490 | 81.8 (81.8) | 79.6 (79.6) | 80.6 (80.6) | 81.6 (81.6) | 81.0 (81.0) |
| mimo-sft-2508 | In-the-Wild | default | Unseen | 1172 | 54.8 (54.8) | 55.6 (55.5) | 53.8 (53.8) | 57.7 (57.6) | 54.2 (54.2) |
| mimo-sft-2508 | Adversarial AAAAB | single | Seen | 168 | 77.4 (77.4) | 74.4 (74.4) | 77.4 (77.4) | 84.5 (84.5) | 58.3 (58.3) |
| mimo-sft-2508 | Adversarial BAAAA | single | Seen | 168 | 58.3 (58.3) | 74.4 (74.4) | 76.2 (76.2) | 74.4 (74.4) | 82.7 (82.7) |
| mimo-sft-2508 | Heterogeneous | single | Seen | 312 | 60.6 (60.6) | 59.6 (59.6) | 55.8 (55.8) | 60.9 (60.9) | 59.3 (59.0) |
| mimo-sft-2508 | Homogeneous | single | Seen | 400 | 84.5 (84.5) | 85.8 (85.8) | 85.8 (85.8) | 85.2 (85.2) | 84.2 (84.2) |
| mimo-sft-2508 | In-the-Wild | single | Seen | 1539 | 67.4 (67.3) | 68.2 (68.2) | 68.9 (68.9) | 69.0 (69.0) | 67.8 (67.6) |
| mimo-sft-2508 | Adversarial AAAAB | single | Unseen | 334 | 66.2 (66.2) | 68.6 (68.6) | 67.4 (67.4) | 66.2 (66.2) | 56.0 (56.0) |
| mimo-sft-2508 | Adversarial BAAAA | single | Unseen | 334 | 54.5 (54.5) | 67.4 (67.1) | 68.9 (68.9) | 66.2 (66.2) | 65.0 (65.0) |
| mimo-sft-2508 | Heterogeneous | single | Unseen | 246 | 52.8 (52.8) | 52.0 (52.0) | 48.4 (48.4) | 51.2 (51.2) | 43.5 (43.5) |
| mimo-sft-2508 | Homogeneous | single | Unseen | 490 | 77.1 (77.1) | 78.6 (78.6) | 75.7 (75.7) | 74.3 (74.3) | 73.5 (73.5) |
| mimo-sft-2508 | In-the-Wild | single | Unseen | 1172 | 63.3 (63.3) | 62.7 (62.7) | 62.2 (62.1) | 62.5 (62.5) | 63.1 (63.1) |
| qwen3vl-8b-instruct | Adversarial AAAAB | default | Seen | 168 | 85.7 (85.7) | 87.5 (87.5) | 85.7 (85.7) | 86.9 (86.9) | 57.7 (57.7) |
| qwen3vl-8b-instruct | Adversarial BAAAA | default | Seen | 168 | 61.3 (61.3) | 83.3 (82.7) | 84.5 (83.9) | 83.3 (82.7) | 85.7 (85.1) |
| qwen3vl-8b-instruct | Heterogeneous | default | Seen | 312 | 67.3 (67.0) | 69.2 (68.6) | 70.5 (69.9) | 68.3 (67.9) | 71.2 (70.5) |
| qwen3vl-8b-instruct | Homogeneous | default | Seen | 400 | 93.5 (93.5) | 92.2 (92.2) | 94.0 (94.0) | 93.2 (93.2) | 93.8 (93.8) |
| qwen3vl-8b-instruct | In-the-Wild | default | Seen | 1539 | 73.1 (73.1) | 75.4 (75.4) | 76.5 (76.5) | 76.1 (76.0) | 76.1 (76.1) |
| qwen3vl-8b-instruct | Adversarial AAAAB | default | Unseen | 334 | 78.1 (78.1) | 76.9 (76.9) | 80.5 (80.5) | 79.6 (79.6) | 49.7 (49.7) |
| qwen3vl-8b-instruct | Adversarial BAAAA | default | Unseen | 334 | 56.0 (55.7) | 74.9 (74.3) | 79.6 (79.0) | 79.0 (78.4) | 77.2 (76.6) |
| qwen3vl-8b-instruct | Heterogeneous | default | Unseen | 246 | 58.1 (58.1) | 65.0 (64.2) | 54.1 (53.3) | 65.0 (64.6) | 56.1 (55.3) |
| qwen3vl-8b-instruct | Homogeneous | default | Unseen | 490 | 84.5 (84.5) | 84.3 (84.3) | 86.3 (86.3) | 85.5 (85.5) | 85.3 (85.3) |
| qwen3vl-8b-instruct | In-the-Wild | default | Unseen | 1172 | 69.6 (69.2) | 70.5 (69.5) | 69.1 (68.3) | 69.2 (68.4) | 68.2 (67.2) |
| qwen3vl-8b-instruct | Adversarial AAAAB | single | Seen | 168 | 82.7 (82.7) | 82.1 (82.1) | 79.8 (79.8) | 85.1 (85.1) | 63.1 (63.1) |
| qwen3vl-8b-instruct | Adversarial BAAAA | single | Seen | 168 | 61.9 (61.9) | 82.7 (82.7) | 81.5 (81.5) | 79.8 (79.8) | 84.5 (84.5) |
| qwen3vl-8b-instruct | Heterogeneous | single | Seen | 312 | 66.7 (66.7) | 68.6 (68.6) | 69.9 (69.9) | 68.6 (68.6) | 71.8 (71.8) |
| qwen3vl-8b-instruct | Homogeneous | single | Seen | 400 | 92.2 (92.2) | 90.0 (90.0) | 90.5 (90.5) | 89.2 (89.2) | 91.5 (91.5) |
| qwen3vl-8b-instruct | In-the-Wild | single | Seen | 1539 | 72.8 (72.8) | 75.8 (75.8) | 76.2 (76.2) | 76.5 (76.5) | 76.3 (76.3) |
| qwen3vl-8b-instruct | Adversarial AAAAB | single | Unseen | 334 | 78.4 (78.4) | 74.6 (74.6) | 79.6 (79.6) | 77.2 (77.2) | 59.6 (59.6) |
| qwen3vl-8b-instruct | Adversarial BAAAA | single | Unseen | 334 | 57.2 (57.2) | 74.3 (74.3) | 79.0 (79.0) | 77.8 (77.8) | 76.3 (76.3) |
| qwen3vl-8b-instruct | Heterogeneous | single | Unseen | 246 | 61.0 (61.0) | 65.0 (65.0) | 55.7 (55.7) | 63.4 (63.4) | 59.8 (59.8) |
| qwen3vl-8b-instruct | Homogeneous | single | Unseen | 490 | 83.5 (83.5) | 83.3 (83.3) | 84.7 (84.7) | 83.3 (83.3) | 83.1 (83.1) |
| qwen3vl-8b-instruct | In-the-Wild | single | Unseen | 1172 | 71.3 (71.3) | 70.7 (70.7) | 69.0 (69.0) | 69.4 (69.4) | 69.2 (69.2) |
| qwen3vl-8b-thinking | Adversarial AAAAB | default | Seen | 168 | 77.4 (77.4) | 77.4 (77.4) | 76.2 (76.2) | 79.2 (79.2) | 50.0 (50.0) |
| qwen3vl-8b-thinking | Adversarial BAAAA | default | Seen | 168 | 54.2 (54.2) | 73.8 (73.8) | 72.6 (72.6) | 72.6 (72.6) | 73.8 (73.8) |
| qwen3vl-8b-thinking | Heterogeneous | default | Seen | 312 | 54.5 (54.5) | 49.0 (49.0) | 49.4 (49.4) | 51.9 (51.9) | 51.9 (51.9) |
| qwen3vl-8b-thinking | Homogeneous | default | Seen | 400 | 90.0 (90.0) | 89.2 (89.2) | 90.0 (90.0) | 90.2 (90.2) | 90.0 (90.0) |
| qwen3vl-8b-thinking | In-the-Wild | default | Seen | 1539 | 61.9 (61.9) | 61.5 (61.5) | 63.2 (63.2) | 64.5 (64.5) | 62.1 (62.1) |
| qwen3vl-8b-thinking | Adversarial AAAAB | default | Unseen | 334 | 67.7 (67.7) | 69.8 (69.8) | 70.4 (70.4) | 68.9 (68.9) | 41.3 (41.3) |
| qwen3vl-8b-thinking | Adversarial BAAAA | default | Unseen | 334 | 41.6 (41.6) | 70.4 (70.4) | 72.5 (72.5) | 72.5 (72.5) | 71.3 (71.3) |
| qwen3vl-8b-thinking | Heterogeneous | default | Unseen | 246 | 46.3 (46.3) | 44.3 (44.3) | 39.0 (39.0) | 43.9 (43.9) | 41.1 (41.1) |
| qwen3vl-8b-thinking | Homogeneous | default | Unseen | 490 | 79.8 (79.8) | 78.8 (79.0) | 79.6 (79.6) | 79.4 (79.4) | 79.6 (79.4) |
| qwen3vl-8b-thinking | In-the-Wild | default | Unseen | 1172 | 55.4 (55.4) | 53.3 (53.3) | 50.9 (50.8) | 53.1 (53.1) | 53.8 (53.8) |
| qwen3vl-8b-thinking | Adversarial AAAAB | single | Seen | 168 | 79.2 (79.2) | 76.2 (76.2) | 76.2 (76.2) | 79.2 (79.2) | 56.5 (56.5) |
| qwen3vl-8b-thinking | Adversarial BAAAA | single | Seen | 168 | 56.0 (56.0) | 78.6 (78.6) | 77.4 (77.4) | 76.8 (76.8) | 81.0 (81.0) |
| qwen3vl-8b-thinking | Heterogeneous | single | Seen | 312 | 67.0 (67.0) | 68.3 (68.3) | 64.1 (64.1) | 62.5 (62.5) | 63.5 (63.5) |
| qwen3vl-8b-thinking | Homogeneous | single | Seen | 400 | 89.0 (89.0) | 87.0 (87.0) | 89.0 (89.0) | 87.8 (87.8) | 88.5 (88.5) |
| qwen3vl-8b-thinking | In-the-Wild | single | Seen | 1539 | 67.4 (67.4) | 69.9 (69.9) | 71.2 (71.2) | 73.6 (73.6) | 70.7 (70.7) |
| qwen3vl-8b-thinking | Adversarial AAAAB | single | Unseen | 334 | 72.5 (72.5) | 72.8 (72.8) | 77.2 (77.2) | 72.5 (72.5) | 50.3 (50.3) |
| qwen3vl-8b-thinking | Adversarial BAAAA | single | Unseen | 334 | 50.3 (50.3) | 70.7 (70.7) | 75.4 (75.4) | 73.7 (73.7) | 73.4 (73.4) |
| qwen3vl-8b-thinking | Heterogeneous | single | Unseen | 246 | 55.7 (55.7) | 52.8 (52.8) | 51.6 (51.6) | 54.9 (54.9) | 53.3 (53.3) |
| qwen3vl-8b-thinking | Homogeneous | single | Unseen | 490 | 79.8 (79.8) | 79.6 (79.6) | 82.0 (82.0) | 79.4 (79.4) | 81.4 (81.4) |
| qwen3vl-8b-thinking | In-the-Wild | single | Unseen | 1172 | 66.6 (66.6) | 65.6 (65.6) | 61.9 (61.9) | 67.0 (67.0) | 64.5 (64.5) |

## (d) Seen vs Unseen gap (unpaired: different images and candidate lists)

gap = Unseen - Seen, points, per-object accuracy. CI = bootstrap resampling each split's images separately; p = two-sided permutation test on per-image accuracy (10,000 reps). Holm family = the rows of one model.

| model | subset | probe | n Seen / Unseen | tolerant Seen -> Unseen | gap [95% CI] | p | Holm p | strict gap [95% CI] |
|---|---|---|---|---|---|---|---|---|
| mimo-rl-2508 | In-the-Wild | default | 1539 / 1172 | 60.6 -> 53.3 | -7.3 [-9.8, -4.6] | 1.0e-04 | 8.0e-04 | -9.3 [-12.0, -6.5] |
| mimo-rl-2508 | In-the-Wild | single | 1539 / 1172 | 69.8 -> 64.9 | -4.8 [-6.8, -3.0] | 1.0e-04 | 8.0e-04 | -5.8 [-8.0, -3.8] |
| mimo-rl-2508 | Homogeneous | default | 400 / 490 | 87.0 -> 79.8 | -7.2 [-11.5, -3.0] | 0.0016 | 0.0048 | -7.2 [-11.8, -2.5] |
| mimo-rl-2508 | Homogeneous | single | 400 / 490 | 88.2 -> 79.7 | -8.5 [-12.3, -4.6] | 1.0e-04 | 8.0e-04 | -9.3 [-13.6, -4.9] |
| mimo-rl-2508 | Heterogeneous | default | 312 / 246 | 48.1 -> 41.5 | -6.7 [-12.3, -1.4] | 0.0148 | 0.0296 | -10.0 [-15.5, -4.4] |
| mimo-rl-2508 | Heterogeneous | single | 312 / 246 | 61.8 -> 53.0 | -8.8 [-12.4, -5.3] | 1.0e-04 | 8.0e-04 | -8.9 [-12.4, -5.2] |
| mimo-rl-2508 | Adversarial | default | 336 / 668 | 70.2 -> 65.1 | -5.1 [-9.7, -0.5] | 0.0291 | 0.0296 | -7.3 [-12.1, -2.5] |
| mimo-rl-2508 | Adversarial | single | 336 / 668 | 77.5 -> 68.1 | -9.4 [-13.1, -5.9] | 1.0e-04 | 8.0e-04 | -11.7 [-15.6, -7.5] |
| mimo-sft-2508 | In-the-Wild | default | 1539 / 1172 | 61.0 -> 55.2 | -5.8 [-8.2, -3.6] | 1.0e-04 | 8.0e-04 | -5.8 [-8.1, -3.5] |
| mimo-sft-2508 | In-the-Wild | single | 1539 / 1172 | 68.3 -> 62.7 | -5.5 [-7.3, -3.5] | 1.0e-04 | 8.0e-04 | -5.5 [-7.4, -3.6] |
| mimo-sft-2508 | Homogeneous | default | 400 / 490 | 85.2 -> 80.9 | -4.3 [-8.6, -0.2] | 0.0535 | 0.0535 | -4.3 [-8.6, +0.1] |
| mimo-sft-2508 | Homogeneous | single | 400 / 490 | 85.1 -> 75.8 | -9.3 [-13.2, -5.4] | 1.0e-04 | 8.0e-04 | -9.3 [-13.0, -5.6] |
| mimo-sft-2508 | Heterogeneous | default | 312 / 246 | 49.4 -> 42.1 | -7.3 [-12.1, -2.6] | 0.0037 | 0.0074 | -7.3 [-11.9, -2.5] |
| mimo-sft-2508 | Heterogeneous | single | 312 / 246 | 59.2 -> 49.6 | -9.6 [-13.1, -6.3] | 1.0e-04 | 8.0e-04 | -9.6 [-13.0, -6.0] |
| mimo-sft-2508 | Adversarial | default | 336 / 668 | 70.8 -> 64.4 | -6.4 [-10.4, -2.5] | 0.0023 | 0.0069 | -6.3 [-10.5, -2.5] |
| mimo-sft-2508 | Adversarial | single | 336 / 668 | 73.8 -> 64.6 | -9.2 [-13.0, -5.4] | 1.0e-04 | 8.0e-04 | -9.2 [-12.8, -5.4] |
| qwen3vl-8b-instruct | In-the-Wild | default | 1539 / 1172 | 75.5 -> 69.3 | -6.1 [-8.0, -4.2] | 1.0e-04 | 8.0e-04 | -6.9 [-8.8, -5.1] |
| qwen3vl-8b-instruct | In-the-Wild | single | 1539 / 1172 | 75.5 -> 69.9 | -5.6 [-7.4, -3.8] | 1.0e-04 | 8.0e-04 | -5.6 [-7.3, -3.8] |
| qwen3vl-8b-instruct | Homogeneous | default | 400 / 490 | 93.3 -> 85.2 | -8.2 [-11.6, -4.6] | 1.0e-04 | 8.0e-04 | -8.2 [-11.9, -4.5] |
| qwen3vl-8b-instruct | Homogeneous | single | 400 / 490 | 90.7 -> 83.6 | -7.1 [-10.7, -3.5] | 4.0e-04 | 0.0012 | -7.1 [-10.7, -3.5] |
| qwen3vl-8b-instruct | Heterogeneous | default | 312 / 246 | 69.3 -> 59.7 | -9.6 [-13.2, -6.0] | 1.0e-04 | 8.0e-04 | -9.7 [-13.4, -5.9] |
| qwen3vl-8b-instruct | Heterogeneous | single | 312 / 246 | 69.1 -> 61.0 | -8.1 [-11.6, -4.5] | 1.0e-04 | 8.0e-04 | -8.1 [-11.7, -4.5] |
| qwen3vl-8b-instruct | Adversarial | default | 336 / 668 | 80.2 -> 73.2 | -7.0 [-10.6, -3.5] | 4.0e-04 | 0.0012 | -7.0 [-10.7, -3.4] |
| qwen3vl-8b-instruct | Adversarial | single | 336 / 668 | 78.3 -> 73.4 | -4.9 [-8.6, -1.2] | 0.0117 | 0.0117 | -4.9 [-8.4, -1.4] |
| qwen3vl-8b-thinking | In-the-Wild | default | 1539 / 1172 | 62.6 -> 53.3 | -9.3 [-11.8, -6.7] | 1.0e-04 | 8.0e-04 | -9.3 [-12.0, -6.9] |
| qwen3vl-8b-thinking | In-the-Wild | single | 1539 / 1172 | 70.6 -> 65.1 | -5.4 [-7.4, -3.6] | 1.0e-04 | 8.0e-04 | -5.4 [-7.2, -3.5] |
| qwen3vl-8b-thinking | Homogeneous | default | 400 / 490 | 89.9 -> 79.4 | -10.5 [-14.5, -6.3] | 1.0e-04 | 8.0e-04 | -10.5 [-14.9, -6.0] |
| qwen3vl-8b-thinking | Homogeneous | single | 400 / 490 | 88.2 -> 80.4 | -7.8 [-11.5, -3.9] | 1.0e-04 | 8.0e-04 | -7.8 [-11.8, -4.1] |
| qwen3vl-8b-thinking | Heterogeneous | default | 312 / 246 | 51.3 -> 42.9 | -8.4 [-13.8, -3.5] | 0.0024 | 0.0072 | -8.4 [-13.7, -3.0] |
| qwen3vl-8b-thinking | Heterogeneous | single | 312 / 246 | 65.1 -> 53.7 | -11.4 [-15.0, -8.0] | 1.0e-04 | 8.0e-04 | -11.4 [-15.0, -7.7] |
| qwen3vl-8b-thinking | Adversarial | default | 336 / 668 | 70.7 -> 64.6 | -6.1 [-10.9, -1.7] | 0.0129 | 0.0258 | -6.1 [-10.6, -1.5] |
| qwen3vl-8b-thinking | Adversarial | single | 336 / 668 | 73.7 -> 68.9 | -4.8 [-8.4, -0.8] | 0.0189 | 0.0258 | -4.8 [-8.7, -1.0] |

