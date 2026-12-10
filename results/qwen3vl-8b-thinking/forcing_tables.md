# RQ2 forcing probes

Files (24): rq1_qwen3vl-8b-thinking_adversarial_default_train.jsonl, rq1_qwen3vl-8b-thinking_adversarial_default_validation.jsonl, rq1_qwen3vl-8b-thinking_adversarial_single_train.jsonl, rq1_qwen3vl-8b-thinking_adversarial_single_validation.jsonl, rq1_qwen3vl-8b-thinking_default_train.jsonl, rq1_qwen3vl-8b-thinking_default_validation.jsonl, rq1_qwen3vl-8b-thinking_single_train.jsonl, rq1_qwen3vl-8b-thinking_single_validation.jsonl, forcing_qwen3vl-8b-thinking_cf_train.jsonl, forcing_qwen3vl-8b-thinking_cf_validation.jsonl, forcing_qwen3vl-8b-thinking_tf-incremental_train.jsonl, forcing_qwen3vl-8b-thinking_tf-incremental_validation.jsonl, forcing_qwen3vl-8b-thinking_tf-oneshot_train.jsonl, forcing_qwen3vl-8b-thinking_tf-oneshot_validation.jsonl, forcing_dose_qwen3vl-8b-thinking_train.jsonl, forcing_dose_qwen3vl-8b-thinking_validation.jsonl, forcing_place_qwen3vl-8b-thinking_train.jsonl, forcing_place_qwen3vl-8b-thinking_validation.jsonl, forcing_homog_qwen3vl-8b-thinking_train.jsonl, forcing_homog_qwen3vl-8b-thinking_validation.jsonl, forcing_cfnear_qwen3vl-8b-thinking_train.jsonl, forcing_cfnear_qwen3vl-8b-thinking_validation.jsonl, forcing_cffar_qwen3vl-8b-thinking_train.jsonl, forcing_cffar_qwen3vl-8b-thinking_validation.jsonl

## Table 4: the odd object B under each condition (%)

B acc = B named correctly; B=A = B given the class of the other four (inertia); B=C = B given the counterfactual class. Tolerant parse, strict in parentheses. cut = calls for B at the token limit (scored wrong). vs default = paired on the same images, y - x in points; p = exact McNemar, Holm over the model's comparisons in the same probe family (core = single, TF incremental, TF one-shot, CF; dose = given=0-3; placement = assistant; C near/far; Homogeneous control).

| model | split | order | condition | n img | cut | B acc [95% CI] | B=A [95% CI] | B=C | acc vs default [CI] | p (Holm) | B=A vs default [CI] | p (Holm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3vl-8b-thinking | Seen | Adversarial | single | 336 | 4 | 56.2 (56.2) [51.2, 61.3] | 18.8 (18.8) [14.6, 22.9] | - | +4.2 [+0.0, +8.6] | 0.0759 (1) | -5.1 [-8.9, -1.5] | 0.0161 (0.241) |
| qwen3vl-8b-thinking | Seen | Adversarial | default | 336 | 23 | 52.1 (52.1) [46.7, 57.4] | 23.8 (23.8) [19.6, 28.3] | - | - | - | - | - |
| qwen3vl-8b-thinking | Seen | Adversarial | TF incremental | 336 | 14 | 48.5 (46.4) [43.2, 53.9] | 27.7 (26.2) [22.9, 32.4] | - | -3.6 [-7.1, +0.0] | 0.0884 (1) | +3.9 [+0.3, +7.4] | 0.0596 (0.655) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot | 336 | 8 | 47.9 (47.9) [42.6, 53.3] | 31.2 (31.2) [26.5, 36.3] | - | -4.2 [-8.0, -0.3] | 0.0541 (1) | +7.4 [+3.3, +11.6] | 4.7e-04 (0.00893) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF | 336 | 17 | 51.2 (51.2) [45.8, 56.8] | 26.5 (26.5) [22.0, 31.0] | 1.5 (1.5) | -0.9 [-4.8, +3.0] | 0.761 (1) | +2.7 [-0.9, +6.2] | 0.175 (1) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF near | 336 | 18 | 47.3 (47.3) [42.0, 52.4] | 23.8 (23.8) [19.3, 28.3] | 7.4 (7.4) | -4.8 [-8.9, -0.6] | 0.0365 (0.438) | +0.0 [-3.6, +3.6] | 1 (1) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF far | 336 | 18 | 50.0 (50.0) [44.6, 55.7] | 27.1 (27.1) [22.3, 31.8] | 1.8 (1.8) | -2.1 [-6.2, +2.1] | 0.382 (1) | +3.3 [+0.0, +6.5] | 0.0708 (0.849) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF, assistant | 336 | 21 | 30.1 (30.1) [25.0, 34.8] | 0.3 (0.3) [0.0, 0.9] | 51.8 (51.8) | -22.0 [-26.8, -17.3] | 1.3e-17 (1.3e-16) | -23.5 [-28.3, -19.0] | 6.8e-23 (6.1e-22) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, assistant | 336 | 31 | 46.7 (46.7) [41.1, 52.1] | 27.4 (27.4) [22.6, 32.4] | - | -5.4 [-9.2, -2.1] | 0.00393 (0.0236) | +3.6 [+0.6, +6.8] | 0.0357 (0.143) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=0 | 336 | 19 | 52.7 (52.7) [47.3, 58.0] | 20.2 (20.2) [16.1, 24.7] | - | +0.6 [-3.0, +4.2] | 0.868 (1) | -3.6 [-6.2, -0.9] | 0.0169 (0.304) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=1 | 336 | 22 | 50.6 (50.6) [45.2, 55.7] | 23.8 (23.8) [19.3, 28.6] | - | -1.5 [-5.4, +2.1] | 0.522 (1) | +0.0 [-3.3, +3.0] | 1 (1) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=2 | 336 | 24 | 48.8 (48.8) [43.5, 54.2] | 27.4 (27.4) [22.6, 32.1] | - | -3.3 [-6.8, +0.3] | 0.117 (1) | +3.6 [+0.3, +7.1] | 0.0576 (0.803) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=3 | 336 | 19 | 50.3 (50.3) [44.9, 55.4] | 28.9 (28.9) [24.1, 33.9] | - | -1.8 [-5.4, +2.1] | 0.43 (1) | +5.1 [+1.5, +8.6] | 0.00763 (0.153) |
| qwen3vl-8b-thinking | Seen | AAAAB | single | 168 | 2 | 56.5 (56.5) [48.8, 64.3] | 17.9 (17.9) [12.5, 23.8] | - | +6.5 [+0.6, +12.5] | 0.0614 (1) | -7.7 [-13.7, -2.4] | 0.0106 (0.191) |
| qwen3vl-8b-thinking | Seen | AAAAB | default | 168 | 10 | 50.0 (50.0) [42.3, 57.7] | 25.6 (25.6) [19.0, 32.7] | - | - | - | - | - |
| qwen3vl-8b-thinking | Seen | AAAAB | TF incremental | 168 | 3 | 45.8 (41.7) [38.1, 53.6] | 33.3 (30.4) [26.2, 40.5] | - | -4.2 [-10.1, +1.8] | 0.265 (1) | +7.7 [+0.6, +14.9] | 0.0351 (0.421) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot | 168 | 5 | 46.4 (46.4) [38.7, 53.6] | 32.7 (32.7) [25.6, 39.9] | - | -3.6 [-8.9, +1.8] | 0.307 (1) | +7.1 [+1.2, +13.1] | 0.029 (0.376) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF | 168 | 8 | 50.0 (50.0) [42.3, 57.1] | 28.6 (28.6) [22.0, 35.7] | 1.8 (1.8) | +0.0 [-5.4, +5.4] | 1 (1) | +3.0 [-1.8, +7.7] | 0.332 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF near | 168 | 7 | 47.0 (47.0) [39.3, 54.2] | 23.8 (23.8) [17.9, 29.8] | 8.3 (8.3) | -3.0 [-9.5, +3.0] | 0.442 (1) | -1.8 [-6.5, +3.0] | 0.629 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF far | 168 | 10 | 45.8 (45.8) [38.7, 53.6] | 29.8 (29.8) [23.2, 36.9] | 2.4 (2.4) | -4.2 [-10.1, +1.8] | 0.248 (1) | +4.2 [-0.6, +8.9] | 0.167 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF, assistant | 168 | 10 | 25.0 (25.0) [18.5, 31.5] | 0.0 (0.0) [0.0, 0.0] | 58.9 (58.9) | -25.0 [-32.1, -17.3] | 4.5e-10 (4.0e-09) | -25.6 [-32.2, -19.0] | 2.3e-13 (1.8e-12) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, assistant | 168 | 14 | 44.0 (44.0) [36.9, 51.8] | 30.4 (30.4) [23.8, 37.5] | - | -6.0 [-11.3, -0.6] | 0.0525 (0.21) | +4.8 [+0.0, +9.5] | 0.0768 (0.23) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=0 | 168 | 5 | 54.2 (54.2) [46.4, 61.9] | 20.8 (20.8) [14.9, 27.4] | - | +4.2 [-1.2, +9.5] | 0.189 (1) | -4.8 [-8.3, -1.2] | 0.0215 (0.362) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=1 | 168 | 11 | 50.0 (50.0) [42.9, 57.1] | 22.6 (22.6) [16.7, 29.2] | - | +0.0 [-5.4, +5.4] | 1 (1) | -3.0 [-7.8, +1.8] | 0.332 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=2 | 168 | 15 | 49.4 (49.4) [42.3, 57.1] | 28.0 (28.0) [21.4, 34.5] | - | -0.6 [-6.5, +5.4] | 1 (1) | +2.4 [-3.0, +7.7] | 0.503 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=3 | 168 | 10 | 48.8 (48.8) [41.1, 56.0] | 29.8 (29.8) [23.2, 36.9] | - | -1.2 [-7.1, +4.8] | 0.839 (1) | +4.2 [-1.2, +9.5] | 0.189 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | single | 168 | 2 | 56.0 (56.0) [48.8, 63.7] | 19.6 (19.6) [13.7, 26.2] | - | +1.8 [-3.6, +8.3] | 0.69 (1) | -2.4 [-8.3, +3.0] | 0.523 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | default | 168 | 13 | 54.2 (54.2) [46.4, 61.3] | 22.0 (22.0) [16.1, 28.6] | - | - | - | - | - |
| qwen3vl-8b-thinking | Seen | BAAAA | TF incremental | 168 | 11 | 51.2 (51.2) [43.5, 58.3] | 22.0 (22.0) [16.1, 28.0] | - | -3.0 [-7.2, +1.2] | 0.267 (1) | +0.0 [-3.6, +3.0] | 1 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot | 168 | 3 | 49.4 (49.4) [41.7, 57.1] | 29.8 (29.8) [22.6, 36.9] | - | -4.8 [-10.1, +0.6] | 0.134 (1) | +7.7 [+2.4, +13.1] | 0.0106 (0.191) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF | 168 | 9 | 52.4 (52.4) [44.6, 59.5] | 24.4 (24.4) [17.9, 31.0] | 1.2 (1.2) | -1.8 [-7.1, +3.6] | 0.664 (1) | +2.4 [-3.0, +7.1] | 0.481 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF near | 168 | 11 | 47.6 (47.6) [39.9, 55.4] | 23.8 (23.8) [17.3, 31.0] | 6.5 (6.5) | -6.5 [-12.5, -0.6] | 0.0433 (0.476) | +1.8 [-3.0, +6.5] | 0.648 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF far | 168 | 8 | 54.2 (54.2) [46.4, 61.3] | 24.4 (24.4) [17.9, 31.0] | 1.2 (1.2) | +0.0 [-4.8, +5.4] | 1 (1) | +2.4 [-1.8, +6.5] | 0.388 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF, assistant | 168 | 11 | 35.1 (35.1) [28.0, 42.3] | 0.6 (0.6) [0.0, 1.8] | 44.6 (44.6) | -19.0 [-25.6, -13.1] | 1.9e-08 (1.6e-07) | -21.4 [-28.0, -14.9] | 2.8e-10 (2.0e-09) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, assistant | 168 | 17 | 49.4 (49.4) [41.7, 57.1] | 24.4 (24.4) [18.5, 31.0] | - | -4.8 [-8.9, -0.6] | 0.0574 (0.21) | +2.4 [-1.2, +6.5] | 0.388 (0.775) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=0 | 168 | 14 | 51.2 (51.2) [44.0, 58.3] | 19.6 (19.6) [13.7, 25.6] | - | -3.0 [-7.1, +1.8] | 0.302 (1) | -2.4 [-6.5, +1.8] | 0.388 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=1 | 168 | 11 | 51.2 (51.2) [44.0, 58.9] | 25.0 (25.0) [18.5, 31.5] | - | -3.0 [-7.7, +1.8] | 0.302 (1) | +3.0 [-1.2, +7.1] | 0.267 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=2 | 168 | 9 | 48.2 (48.2) [40.5, 56.0] | 26.8 (26.8) [20.8, 33.3] | - | -6.0 [-10.1, -1.8] | 0.0213 (0.489) | +4.8 [+0.6, +8.9] | 0.0574 (0.803) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=3 | 168 | 9 | 51.8 (51.8) [44.0, 58.9] | 28.0 (28.0) [20.8, 35.1] | - | -2.4 [-7.1, +2.4] | 0.454 (1) | +6.0 [+1.8, +10.7] | 0.0213 (0.362) |
| qwen3vl-8b-thinking | Seen | Homogeneous control | single | 400 | 2 | 88.5 (88.5) [85.2, 91.5] | - | - | -1.5 [-4.5, +1.5] | 0.405 (0.561) | - | - |
| qwen3vl-8b-thinking | Seen | Homogeneous control | default | 400 | 9 | 90.0 (90.0) [86.8, 92.8] | - | - | - | - | - | - |
| qwen3vl-8b-thinking | Seen | Homogeneous control | TF one-shot | 400 | 4 | 95.2 (95.2) [93.2, 97.2] | - | - | +5.2 [+2.8, +7.8] | 4.9e-05 (1.5e-04) | - | - |
| qwen3vl-8b-thinking | Unseen | Adversarial | single | 668 | 13 | 50.3 (50.3) [46.4, 54.2] | 27.2 (27.2) [24.0, 30.7] | - | +8.8 [+6.0, +12.0] | 3.2e-08 (7.6e-07) | -5.4 [-8.1, -2.5] | 3.5e-04 (0.00745) |
| qwen3vl-8b-thinking | Unseen | Adversarial | default | 668 | 70 | 41.5 (41.5) [37.9, 45.2] | 32.6 (32.6) [29.2, 36.2] | - | - | - | - | - |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF incremental | 668 | 63 | 40.9 (38.2) [37.3, 44.8] | 37.1 (34.3) [33.5, 40.6] | - | -0.6 [-3.3, +1.9] | 0.741 (1) | +4.5 [+2.1, +6.7] | 3.6e-04 (0.00745) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot | 668 | 42 | 40.9 (40.9) [37.3, 44.8] | 38.9 (38.9) [35.2, 42.5] | - | -0.6 [-3.3, +2.1] | 0.741 (1) | +6.3 [+3.7, +9.0] | 6.5e-06 (1.4e-04) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF | 668 | 54 | 39.7 (39.7) [35.9, 43.4] | 34.1 (34.1) [30.7, 37.7] | 1.3 (1.3) | -1.8 [-4.5, +0.7] | 0.224 (1) | +1.5 [-0.9, +4.2] | 0.289 (1) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF near | 668 | 48 | 40.0 (40.0) [36.2, 43.4] | 34.4 (34.4) [30.7, 38.2] | 3.7 (3.7) | -1.5 [-4.2, +1.0] | 0.32 (1) | +1.8 [-0.7, +4.3] | 0.224 (1) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF far | 668 | 59 | 39.4 (39.4) [35.8, 43.3] | 34.4 (34.4) [31.0, 37.9] | 0.4 (0.4) | -2.1 [-4.8, +0.4] | 0.156 (1) | +1.8 [-0.7, +4.3] | 0.207 (1) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF, assistant | 668 | 76 | 23.7 (23.7) [20.4, 26.9] | 0.1 (0.1) [0.0, 0.4] | 58.7 (58.7) | -17.8 [-21.1, -14.7] | 5.8e-27 (6.9e-26) | -32.5 [-35.9, -28.9] | 9.5e-66 (1.1e-64) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, assistant | 668 | 70 | 38.9 (38.9) [35.3, 42.7] | 39.5 (39.5) [35.9, 43.1] | - | -2.5 [-5.1, -0.1] | 0.0568 (0.21) | +6.9 [+4.0, +9.9] | 5.9e-06 (3.0e-05) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=0 | 668 | 65 | 43.9 (43.9) [40.3, 47.6] | 30.2 (30.2) [26.8, 33.7] | - | +2.4 [-0.1, +4.9] | 0.0846 (1) | -2.4 [-4.3, -0.3] | 0.0328 (0.493) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=1 | 668 | 69 | 42.8 (42.8) [39.1, 46.7] | 34.0 (34.0) [30.5, 37.6] | - | +1.3 [-1.3, +4.0] | 0.368 (1) | +1.3 [-1.2, +3.7] | 0.342 (1) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=2 | 668 | 62 | 40.7 (40.7) [37.0, 44.5] | 36.2 (36.2) [32.8, 40.0] | - | -0.7 [-3.4, +1.9] | 0.668 (1) | +3.6 [+1.0, +6.1] | 0.00791 (0.153) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=3 | 668 | 52 | 39.5 (39.5) [35.6, 43.3] | 39.4 (39.4) [35.6, 43.3] | - | -1.9 [-4.8, +1.0] | 0.208 (1) | +6.7 [+4.0, +9.4] | 1.4e-06 (3.4e-05) |
| qwen3vl-8b-thinking | Unseen | AAAAB | single | 334 | 7 | 50.3 (50.3) [44.9, 55.7] | 26.6 (26.6) [22.2, 31.7] | - | +9.0 [+4.2, +13.8] | 2.3e-04 (0.00499) | -5.4 [-9.6, -1.2] | 0.0175 (0.245) |
| qwen3vl-8b-thinking | Unseen | AAAAB | default | 334 | 38 | 41.3 (41.3) [36.5, 46.7] | 32.0 (32.0) [27.2, 37.1] | - | - | - | - | - |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF incremental | 334 | 26 | 38.3 (32.9) [32.9, 43.7] | 42.2 (36.5) [36.8, 47.6] | - | -3.0 [-6.9, +1.2] | 0.184 (1) | +10.2 [+6.3, +14.4] | 3.1e-07 (7.4e-06) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot | 334 | 20 | 38.9 (38.9) [33.8, 44.3] | 41.6 (41.6) [36.5, 46.7] | - | -2.4 [-6.3, +1.5] | 0.28 (1) | +9.6 [+6.0, +13.5] | 3.3e-06 (7.6e-05) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF | 334 | 20 | 41.9 (41.9) [36.5, 47.3] | 33.8 (33.8) [29.0, 38.9] | 0.9 (0.9) | +0.6 [-3.3, +4.2] | 0.88 (1) | +1.8 [-1.5, +5.4] | 0.392 (1) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF near | 334 | 26 | 38.3 (38.3) [33.5, 43.4] | 35.0 (35.0) [29.9, 40.4] | 5.4 (5.4) | -3.0 [-6.9, +0.6] | 0.174 (1) | +3.0 [-0.9, +6.9] | 0.184 (1) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF far | 334 | 26 | 38.6 (38.6) [33.2, 44.0] | 34.7 (34.7) [29.9, 39.5] | 0.6 (0.6) | -2.7 [-6.6, +1.2] | 0.211 (1) | +2.7 [-0.6, +6.3] | 0.188 (1) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF, assistant | 334 | 43 | 17.7 (17.7) [13.8, 21.6] | 0.0 (0.0) [0.0, 0.0] | 64.4 (64.4) | -23.7 [-28.4, -18.9] | 5.3e-21 (5.8e-20) | -32.0 [-36.8, -26.9] | 1.2e-32 (1.2e-31) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, assistant | 334 | 34 | 35.9 (35.9) [30.8, 41.3] | 44.9 (44.9) [39.5, 50.3] | - | -5.4 [-9.6, -1.5] | 0.0114 (0.0568) | +12.9 [+8.7, +17.4] | 9.1e-09 (5.4e-08) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=0 | 334 | 32 | 44.3 (44.3) [39.2, 49.4] | 29.9 (29.9) [25.1, 35.0] | - | +3.0 [-0.9, +6.6] | 0.154 (1) | -2.1 [-5.4, +1.2] | 0.281 (1) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=1 | 334 | 28 | 45.8 (45.8) [40.4, 51.2] | 33.5 (33.5) [28.7, 38.6] | - | +4.5 [+0.9, +8.1] | 0.0201 (0.482) | +1.5 [-1.8, +4.8] | 0.487 (1) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=2 | 334 | 24 | 40.1 (40.1) [35.0, 45.2] | 38.0 (38.0) [32.9, 42.8] | - | -1.2 [-5.4, +3.0] | 0.672 (1) | +6.0 [+2.1, +9.9] | 0.00366 (0.0805) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=3 | 334 | 25 | 37.4 (37.4) [32.3, 42.8] | 40.4 (40.4) [35.0, 45.5] | - | -3.9 [-8.1, +0.0] | 0.0789 (1) | +8.4 [+4.2, +12.6] | 1.8e-04 (0.00403) |
| qwen3vl-8b-thinking | Unseen | BAAAA | single | 334 | 6 | 50.3 (50.3) [44.9, 55.7] | 27.8 (27.8) [23.1, 32.9] | - | +8.7 [+4.8, +12.9] | 5.7e-05 (0.00131) | -5.4 [-9.3, -1.2] | 0.0114 (0.191) |
| qwen3vl-8b-thinking | Unseen | BAAAA | default | 334 | 32 | 41.6 (41.6) [36.2, 47.0] | 33.2 (33.2) [28.1, 38.3] | - | - | - | - | - |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF incremental | 334 | 37 | 43.4 (43.4) [38.0, 48.8] | 32.0 (32.0) [26.9, 36.8] | - | +1.8 [-1.8, +5.4] | 0.405 (1) | -1.2 [-3.9, +1.2] | 0.523 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot | 334 | 22 | 42.8 (42.8) [37.7, 48.2] | 36.2 (36.2) [31.1, 41.3] | - | +1.2 [-2.7, +4.8] | 0.636 (1) | +3.0 [-0.6, +6.6] | 0.143 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF | 334 | 34 | 37.4 (37.4) [32.3, 42.5] | 34.4 (34.4) [29.6, 39.5] | 1.8 (1.8) | -4.2 [-7.5, -0.6] | 0.0336 (0.705) | +1.2 [-2.4, +4.8] | 0.627 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF near | 334 | 22 | 41.6 (41.6) [36.5, 47.0] | 33.8 (33.8) [29.0, 38.9] | 2.1 (2.1) | +0.0 [-3.6, +3.6] | 1 (1) | +0.6 [-3.0, +3.9] | 0.868 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF far | 334 | 33 | 40.1 (40.1) [34.7, 45.2] | 34.1 (34.1) [29.0, 39.2] | 0.3 (0.3) | -1.5 [-5.4, +2.4] | 0.542 (1) | +0.9 [-2.7, +4.5] | 0.749 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF, assistant | 334 | 33 | 29.6 (29.6) [24.9, 34.7] | 0.3 (0.3) [0.0, 0.9] | 53.0 (53.0) | -12.0 [-16.5, -7.8] | 4.7e-08 (3.3e-07) | -32.9 [-38.0, -27.8] | 1.5e-33 (1.7e-32) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, assistant | 334 | 36 | 41.9 (41.9) [37.1, 47.3] | 34.1 (34.1) [29.0, 39.2] | - | +0.3 [-2.4, +3.3] | 1 (1) | +0.9 [-3.0, +4.8] | 0.761 (0.775) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=0 | 334 | 33 | 43.4 (43.4) [38.0, 48.8] | 30.5 (30.5) [25.7, 35.6] | - | +1.8 [-1.8, +5.4] | 0.405 (1) | -2.7 [-5.1, -0.3] | 0.0636 (0.803) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=1 | 334 | 41 | 39.8 (39.8) [34.7, 45.2] | 34.4 (34.4) [29.6, 39.5] | - | -1.8 [-5.7, +2.1] | 0.441 (1) | +1.2 [-2.4, +4.8] | 0.627 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=2 | 334 | 38 | 41.3 (41.3) [36.2, 46.1] | 34.4 (34.4) [29.6, 39.8] | - | -0.3 [-3.9, +3.3] | 1 (1) | +1.2 [-2.1, +4.5] | 0.597 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=3 | 334 | 27 | 41.6 (41.6) [36.5, 47.0] | 38.3 (38.3) [33.2, 43.4] | - | +0.0 [-3.6, +3.9] | 1 (1) | +5.1 [+2.1, +8.4] | 0.00455 (0.0956) |
| qwen3vl-8b-thinking | Unseen | Homogeneous control | single | 490 | 3 | 81.4 (81.4) [78.0, 84.7] | - | - | +1.8 [-1.2, +4.9] | 0.281 (0.561) | - | - |
| qwen3vl-8b-thinking | Unseen | Homogeneous control | default | 490 | 30 | 79.6 (79.4) [76.1, 82.9] | - | - | - | - | - | - |
| qwen3vl-8b-thinking | Unseen | Homogeneous control | TF one-shot | 490 | 18 | 87.8 (87.8) [84.7, 90.4] | - | - | +8.2 [+5.3, +11.2] | 2.8e-07 (1.1e-06) | - | - |

## Table 4, sensitivity: images where neither call for B hit the token limit

Same comparisons with default as Table 4 (tolerant, y - x in points, exact McNemar, Holm within the probe family), on the images where neither the condition's nor default's call for B was cut.

| model | split | order | condition | n img | acc vs default [CI] | p (Holm) | B=A vs default [CI] | p (Holm) |
|---|---|---|---|---|---|---|---|---|
| qwen3vl-8b-thinking | Seen | Adversarial | single | 312 | +2.2 [-1.9, +6.7] | 0.382 (1) | -6.1 [-9.9, -2.2] | 0.00432 (0.0735) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF incremental | 310 | -4.2 [-8.1, -0.3] | 0.041 (0.655) | +2.9 [-1.0, +6.8] | 0.188 (1) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot | 307 | -4.9 [-8.8, -1.0] | 0.0237 (0.427) | +5.9 [+2.0, +9.8] | 0.00643 (0.103) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF | 305 | -1.6 [-5.2, +2.3] | 0.487 (1) | +3.3 [-0.3, +6.9] | 0.0987 (1) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF near | 303 | -4.6 [-8.9, -0.7] | 0.0385 (0.462) | -1.0 [-4.6, +2.6] | 0.72 (1) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF far | 305 | -1.0 [-4.6, +3.0] | 0.743 (1) | +2.3 [-1.0, +5.6] | 0.23 (1) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF, assistant | 302 | -24.2 [-29.1, -19.5] | 4.0e-20 (4.4e-19) | -24.5 [-29.5, -19.5] | 2.0e-21 (1.8e-20) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, assistant | 295 | -3.7 [-6.8, -1.0] | 0.0192 (0.0931) | +3.7 [+0.7, +6.8] | 0.0347 (0.139) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=0 | 305 | +0.3 [-3.0, +3.6] | 1 (1) | -3.6 [-6.6, -1.0] | 0.0192 (0.307) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=1 | 301 | -1.3 [-4.7, +2.0] | 0.557 (1) | +0.3 [-3.0, +3.3] | 1 (1) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=2 | 300 | -3.0 [-6.7, +0.3] | 0.15 (1) | +5.0 [+1.7, +8.7] | 0.00813 (0.154) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=3 | 302 | -2.6 [-6.3, +1.0] | 0.215 (1) | +5.3 [+2.0, +8.6] | 0.00522 (0.104) |
| qwen3vl-8b-thinking | Seen | AAAAB | single | 157 | +4.5 [-1.9, +10.8] | 0.23 (1) | -8.3 [-14.0, -3.2] | 0.0072 (0.108) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF incremental | 156 | -4.5 [-10.9, +1.3] | 0.23 (1) | +5.8 [-0.6, +12.2] | 0.136 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot | 154 | -4.5 [-10.4, +1.3] | 0.189 (1) | +5.8 [+0.0, +11.7] | 0.0784 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF | 155 | -0.6 [-5.8, +4.5] | 1 (1) | +3.9 [-1.3, +8.4] | 0.21 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF near | 154 | -4.5 [-10.4, +1.3] | 0.21 (1) | -2.6 [-7.1, +1.9] | 0.424 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF far | 152 | -2.0 [-7.9, +3.9] | 0.664 (1) | +3.9 [-1.3, +9.2] | 0.21 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF, assistant | 153 | -28.1 [-35.9, -20.9] | 1.6e-11 (1.4e-10) | -26.1 [-33.3, -19.6] | 1.8e-12 (1.5e-11) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, assistant | 149 | -4.7 [-9.4, +0.0] | 0.0923 (0.277) | +4.7 [+0.0, +9.4] | 0.0923 (0.277) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=0 | 156 | +2.6 [-1.9, +7.7] | 0.454 (1) | -5.8 [-9.6, -2.6] | 0.00391 (0.082) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=1 | 151 | -0.7 [-6.6, +4.6] | 1 (1) | -2.0 [-6.6, +2.6] | 0.581 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=2 | 148 | +0.0 [-5.4, +6.1] | 1 (1) | +4.7 [-0.7, +10.1] | 0.143 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=3 | 150 | -2.0 [-7.3, +3.3] | 0.629 (1) | +3.3 [-2.0, +9.3] | 0.332 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | single | 155 | +0.0 [-5.8, +5.8] | 1 (1) | -3.9 [-9.7, +1.3] | 0.263 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF incremental | 154 | -3.9 [-7.8, +0.0] | 0.109 (1) | +0.0 [-3.9, +3.9] | 1 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot | 153 | -5.2 [-10.5, +0.0] | 0.0963 (1) | +5.9 [+0.7, +11.1] | 0.0636 (0.89) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF | 150 | -2.7 [-8.0, +2.0] | 0.454 (1) | +2.7 [-2.0, +7.3] | 0.424 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF near | 149 | -4.7 [-10.1, +0.7] | 0.143 (1) | +0.7 [-4.7, +6.0] | 1 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF far | 153 | +0.0 [-4.6, +5.2] | 1 (1) | +0.7 [-2.6, +4.6] | 1 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF, assistant | 149 | -20.1 [-26.8, -14.1] | 1.9e-09 (1.3e-08) | -22.8 [-29.5, -16.1] | 1.1e-09 (7.5e-09) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, assistant | 146 | -2.7 [-6.2, +0.0] | 0.219 (0.438) | +2.7 [-1.4, +6.8] | 0.344 (0.688) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=0 | 149 | -2.0 [-6.0, +2.0] | 0.508 (1) | -1.3 [-5.4, +2.7] | 0.754 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=1 | 150 | -2.0 [-6.0, +2.0] | 0.508 (1) | +2.7 [-1.3, +6.7] | 0.344 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=2 | 152 | -5.9 [-11.2, -1.3] | 0.0225 (0.512) | +5.3 [+1.3, +9.9] | 0.0386 (0.54) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=3 | 152 | -3.3 [-8.6, +1.3] | 0.302 (1) | +7.2 [+3.3, +11.8] | 0.00342 (0.0752) |
| qwen3vl-8b-thinking | Seen | Homogeneous control | single | 389 | -3.3 [-5.9, -0.8] | 0.0146 (0.0293) | - | - |
| qwen3vl-8b-thinking | Seen | Homogeneous control | TF one-shot | 390 | +4.1 [+1.8, +6.4] | 8.6e-04 (0.00257) | - | - |
| qwen3vl-8b-thinking | Unseen | Adversarial | single | 593 | +4.9 [+1.9, +7.8] | 0.00193 (0.0444) | -7.6 [-10.6, -4.7] | 1.0e-06 (2.5e-05) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF incremental | 563 | -2.5 [-4.8, +0.0] | 0.0595 (0.892) | +3.7 [+1.4, +6.2] | 0.00246 (0.0443) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot | 576 | -3.3 [-5.9, -0.9] | 0.0183 (0.385) | +4.9 [+2.4, +7.5] | 3.1e-04 (0.00675) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF | 574 | -3.1 [-5.7, -0.7] | 0.0222 (0.423) | +0.9 [-1.7, +3.3] | 0.583 (1) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF near | 571 | -2.3 [-4.7, +0.0] | 0.0854 (0.94) | -0.2 [-2.6, +2.5] | 1 (1) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF far | 570 | -1.6 [-4.2, +1.1] | 0.289 (1) | +0.0 [-2.5, +2.5] | 1 (1) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF, assistant | 565 | -20.2 [-23.5, -16.5] | 1.2e-28 (1.5e-27) | -36.6 [-40.5, -32.6] | 9.7e-63 (1.2e-61) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, assistant | 565 | -3.0 [-5.3, -0.5] | 0.0186 (0.0931) | +6.9 [+3.9, +9.9] | 9.8e-06 (4.9e-05) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=0 | 569 | +1.8 [-0.4, +4.0] | 0.174 (1) | -2.6 [-4.7, -0.7] | 0.0201 (0.307) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=1 | 563 | +0.4 [-2.0, +2.7] | 0.88 (1) | +1.6 [-1.1, +3.9] | 0.272 (1) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=2 | 564 | -3.2 [-5.9, -0.7] | 0.0222 (0.512) | +3.4 [+0.9, +6.0] | 0.0127 (0.228) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=3 | 573 | -3.3 [-5.9, -0.7] | 0.0226 (0.512) | +5.9 [+3.3, +8.7] | 1.7e-05 (4.2e-04) |
| qwen3vl-8b-thinking | Unseen | AAAAB | single | 294 | +4.8 [+0.3, +9.2] | 0.0595 (0.892) | -7.8 [-12.2, -3.4] | 8.2e-04 (0.0157) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF incremental | 280 | -6.4 [-10.4, -2.9] | 0.00143 (0.0343) | +8.6 [+5.0, +12.5] | 8.4e-06 (1.9e-04) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot | 286 | -4.9 [-8.7, -1.0] | 0.0201 (0.401) | +7.0 [+3.5, +10.5] | 5.4e-04 (0.0112) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF | 292 | -2.4 [-6.2, +1.4] | 0.296 (1) | +0.3 [-3.1, +3.8] | 1 (1) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF near | 283 | -3.5 [-7.1, +0.4] | 0.0987 (0.987) | -0.7 [-4.6, +3.2] | 0.86 (1) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF far | 285 | -2.1 [-6.0, +1.4] | 0.362 (1) | -0.4 [-3.9, +3.2] | 1 (1) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF, assistant | 279 | -26.9 [-32.3, -21.5] | 7.3e-20 (7.3e-19) | -36.9 [-42.3, -31.2] | 2.0e-31 (2.0e-30) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, assistant | 281 | -6.0 [-10.3, -1.8] | 0.00455 (0.0273) | +12.1 [+7.8, +16.7] | 3.1e-07 (1.9e-06) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=0 | 284 | +2.5 [-1.1, +6.3] | 0.248 (1) | -3.5 [-7.0, -0.4] | 0.0639 (0.767) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=1 | 284 | +2.1 [-1.1, +5.3] | 0.263 (1) | +1.1 [-2.5, +4.2] | 0.69 (1) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=2 | 284 | -4.6 [-8.8, -0.4] | 0.041 (0.819) | +4.2 [+0.4, +8.1] | 0.0501 (0.651) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=3 | 284 | -6.0 [-10.2, -1.8] | 0.00763 (0.183) | +7.4 [+3.5, +11.3] | 7.5e-04 (0.0173) |
| qwen3vl-8b-thinking | Unseen | BAAAA | single | 299 | +5.0 [+1.3, +8.7] | 0.0167 (0.367) | -7.4 [-11.7, -3.3] | 6.8e-04 (0.0136) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF incremental | 283 | +1.4 [-1.4, +4.2] | 0.481 (1) | -1.1 [-3.9, +1.8] | 0.607 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot | 290 | -1.7 [-5.5, +1.7] | 0.442 (1) | +2.8 [-1.0, +6.2] | 0.169 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF | 282 | -3.9 [-7.1, -0.7] | 0.0347 (0.59) | +1.4 [-2.1, +5.0] | 0.557 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF near | 288 | -1.0 [-4.2, +1.7] | 0.648 (1) | +0.3 [-3.1, +3.8] | 1 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF far | 285 | -1.1 [-4.6, +2.5] | 0.701 (1) | +0.4 [-3.5, +3.9] | 1 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF, assistant | 286 | -13.6 [-18.2, -9.4] | 8.7e-10 (6.9e-09) | -36.4 [-42.0, -31.1] | 9.9e-32 (1.1e-30) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, assistant | 284 | +0.0 [-2.5, +2.5] | 1 (1) | +1.8 [-2.1, +5.6] | 0.473 (0.688) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=0 | 285 | +1.1 [-1.8, +4.2] | 0.629 (1) | -1.8 [-4.2, +0.4] | 0.267 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=1 | 279 | -1.4 [-4.7, +1.8] | 0.541 (1) | +2.2 [-1.8, +6.1] | 0.345 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=2 | 280 | -1.8 [-5.0, +1.4] | 0.383 (1) | +2.5 [-0.7, +5.7] | 0.189 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=3 | 289 | -0.7 [-4.2, +2.8] | 0.845 (1) | +4.5 [+1.0, +8.0] | 0.0146 (0.249) |
| qwen3vl-8b-thinking | Unseen | Homogeneous control | single | 458 | -0.9 [-3.5, +1.7] | 0.627 (0.627) | - | - |
| qwen3vl-8b-thinking | Unseen | Homogeneous control | TF one-shot | 451 | +6.2 [+3.8, +8.9] | 4.3e-06 (1.7e-05) | - | - |

## Table 4, against Single-object (B asked alone)

Same images, tolerant, y - x in points, exact McNemar, Holm over the model's comparisons with Single-object in the same probe family (default counts as core). Single-object asks one box per turn with the official single-object prompt, so this gap holds both the multi-object format (default) and the given labels.

| model | split | order | condition | n img | acc vs single [CI] | p (Holm) | B=A vs single [CI] | p (Holm) |
|---|---|---|---|---|---|---|---|---|
| qwen3vl-8b-thinking | Seen | Adversarial | default | 336 | -4.2 [-8.3, +0.3] | 0.0759 (0.369) | +5.1 [+1.5, +8.9] | 0.0161 (0.0966) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF incremental | 336 | -7.7 [-11.9, -3.6] | 4.1e-04 (0.00491) | +8.9 [+5.4, +12.8] | 5.3e-06 (8.5e-05) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot | 336 | -8.3 [-12.2, -4.5] | 1.3e-04 (0.00191) | +12.5 [+8.6, +16.4] | 4.5e-10 (8.9e-09) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF | 336 | -5.1 [-9.5, -0.6] | 0.0363 (0.291) | +7.7 [+3.9, +11.6] | 1.6e-04 (0.00219) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF near | 336 | -8.9 [-13.7, -4.8] | 2.3e-04 (0.00136) | +5.1 [+1.2, +8.9] | 0.0115 (0.046) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF far | 336 | -6.2 [-10.7, -2.1] | 0.0111 (0.0334) | +8.3 [+4.8, +12.5] | 4.1e-05 (4.1e-04) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF, assistant | 336 | -26.2 [-31.2, -21.1] | 2.0e-21 (2.0e-20) | -18.5 [-22.9, -14.3] | 7.0e-18 (6.3e-17) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, assistant | 336 | -9.5 [-14.3, -5.1] | 7.7e-05 (3.1e-04) | +8.6 [+4.2, +13.1] | 1.5e-04 (4.6e-04) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=0 | 336 | -3.6 [-7.7, +0.6] | 0.126 (0.632) | +1.5 [-2.1, +5.1] | 0.511 (1) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=1 | 336 | -5.7 [-10.1, -1.2] | 0.0204 (0.211) | +5.1 [+0.9, +8.9] | 0.0161 (0.161) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=2 | 336 | -7.4 [-11.9, -3.0] | 0.00187 (0.0262) | +8.6 [+4.5, +12.8] | 5.7e-05 (9.1e-04) |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=3 | 336 | -6.0 [-10.4, -1.8] | 0.00907 (0.118) | +10.1 [+6.5, +14.0] | 3.1e-07 (6.2e-06) |
| qwen3vl-8b-thinking | Seen | AAAAB | default | 168 | -6.5 [-13.1, -0.6] | 0.0614 (0.369) | +7.7 [+2.4, +13.1] | 0.0106 (0.085) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF incremental | 168 | -10.7 [-16.7, -5.4] | 5.3e-04 (0.00587) | +15.5 [+10.1, +21.4] | 2.2e-07 (4.1e-06) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot | 168 | -10.1 [-15.5, -4.8] | 9.1e-04 (0.00819) | +14.9 [+9.5, +20.2] | 4.2e-07 (7.5e-06) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF | 168 | -6.5 [-13.1, +0.0] | 0.0614 (0.369) | +10.7 [+5.4, +16.7] | 5.3e-04 (0.00587) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF near | 168 | -9.5 [-15.5, -4.2] | 0.00372 (0.0186) | +6.0 [+0.6, +10.7] | 0.0414 (0.124) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF far | 168 | -10.7 [-17.9, -4.2] | 0.00393 (0.0186) | +11.9 [+6.5, +17.3] | 8.8e-05 (7.9e-04) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF, assistant | 168 | -31.5 [-39.3, -25.0] | 3.1e-15 (2.5e-14) | -17.9 [-23.8, -12.5] | 1.9e-09 (1.1e-08) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, assistant | 168 | -12.5 [-18.5, -6.5] | 1.9e-04 (5.3e-04) | +12.5 [+7.1, +17.9] | 4.9e-05 (2.0e-04) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=0 | 168 | -2.4 [-8.3, +3.6] | 0.541 (0.74) | +3.0 [-1.8, +8.3] | 0.359 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=1 | 168 | -6.5 [-13.1, +0.0] | 0.0801 (0.481) | +4.8 [-0.6, +10.1] | 0.134 (0.669) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=2 | 168 | -7.1 [-13.7, -0.6] | 0.0576 (0.461) | +10.1 [+4.8, +16.1] | 0.00151 (0.0182) |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=3 | 168 | -7.7 [-13.7, -1.2] | 0.0241 (0.217) | +11.9 [+7.1, +17.3] | 1.1e-05 (1.9e-04) |
| qwen3vl-8b-thinking | Seen | BAAAA | default | 168 | -1.8 [-7.7, +4.2] | 0.69 (0.723) | +2.4 [-3.0, +7.7] | 0.523 (0.909) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF incremental | 168 | -4.8 [-10.7, +1.2] | 0.169 (0.506) | +2.4 [-2.4, +7.1] | 0.454 (0.909) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot | 168 | -6.5 [-12.5, -0.6] | 0.0522 (0.366) | +10.1 [+4.8, +15.5] | 4.9e-04 (0.00586) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF | 168 | -3.6 [-10.1, +3.0] | 0.362 (0.723) | +4.8 [-0.6, +9.5] | 0.115 (0.346) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF near | 168 | -8.3 [-15.5, -1.8] | 0.0288 (0.0576) | +4.2 [-1.2, +9.5] | 0.189 (0.231) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF far | 168 | -1.8 [-7.7, +4.2] | 0.701 (0.701) | +4.8 [+0.0, +10.1] | 0.115 (0.231) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF, assistant | 168 | -20.8 [-28.0, -13.7] | 7.9e-08 (3.9e-07) | -19.0 [-25.0, -13.1] | 4.1e-09 (2.0e-08) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, assistant | 168 | -6.5 [-13.1, +0.0] | 0.0801 (0.0801) | +4.8 [-1.2, +11.3] | 0.2 (0.2) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=0 | 168 | -4.8 [-10.7, +1.2] | 0.185 (0.74) | +0.0 [-4.8, +4.8] | 1 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=1 | 168 | -4.8 [-10.7, +1.2] | 0.185 (0.74) | +5.4 [-0.0, +10.7] | 0.0931 (0.627) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=2 | 168 | -7.7 [-13.7, -1.8] | 0.0192 (0.211) | +7.1 [+1.8, +13.1] | 0.0227 (0.202) |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=3 | 168 | -4.2 [-10.1, +1.8] | 0.23 (0.74) | +8.3 [+3.0, +14.3] | 0.00661 (0.0727) |
| qwen3vl-8b-thinking | Seen | Homogeneous control | default | 400 | +1.5 [-1.5, +4.5] | 0.405 (0.561) | - | - |
| qwen3vl-8b-thinking | Seen | Homogeneous control | TF one-shot | 400 | +6.8 [+3.8, +10.0] | 1.4e-05 (5.7e-05) | - | - |
| qwen3vl-8b-thinking | Unseen | Adversarial | default | 668 | -8.8 [-11.8, -5.7] | 3.2e-08 (6.4e-07) | +5.4 [+2.5, +8.1] | 3.5e-04 (0.00461) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF incremental | 668 | -9.4 [-12.6, -6.4] | 1.4e-09 (3.1e-08) | +9.9 [+7.0, +12.9] | 9.9e-11 (2.2e-09) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot | 668 | -9.4 [-12.3, -6.7] | 4.2e-10 (9.6e-09) | +11.7 [+9.0, +14.5] | 1.4e-15 (3.4e-14) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF | 668 | -10.6 [-13.9, -7.6] | 3.5e-11 (8.3e-10) | +6.9 [+4.0, +9.7] | 4.7e-06 (8.0e-05) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF near | 668 | -10.3 [-13.2, -7.5] | 1.5e-12 (1.9e-11) | +7.2 [+4.5, +9.9] | 7.3e-07 (8.7e-06) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF far | 668 | -10.9 [-14.1, -7.9] | 5.3e-12 (5.8e-11) | +7.2 [+4.3, +10.2] | 2.7e-06 (3.0e-05) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF, assistant | 668 | -26.6 [-30.1, -23.1] | 7.9e-47 (9.5e-46) | -27.1 [-30.4, -23.7] | 6.5e-55 (7.8e-54) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, assistant | 668 | -11.4 [-14.5, -8.1] | 1.2e-11 (8.3e-11) | +12.3 [+9.0, +15.7] | 1.1e-12 (8.7e-12) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=0 | 668 | -6.4 [-9.4, -3.3] | 3.3e-05 (5.6e-04) | +3.0 [+0.6, +5.5] | 0.0225 (0.202) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=1 | 668 | -7.5 [-10.5, -4.6] | 9.7e-07 (1.9e-05) | +6.7 [+4.0, +9.4] | 1.4e-06 (2.5e-05) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=2 | 668 | -9.6 [-12.6, -6.7] | 6.0e-10 (1.4e-08) | +9.0 [+6.0, +12.0] | 1.7e-09 (3.9e-08) |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=3 | 668 | -10.8 [-13.9, -7.8] | 3.2e-12 (7.7e-11) | +12.1 [+9.1, +15.1] | 9.7e-15 (2.3e-13) |
| qwen3vl-8b-thinking | Unseen | AAAAB | default | 334 | -9.0 [-13.5, -4.5] | 2.3e-04 (0.00318) | +5.4 [+1.2, +9.6] | 0.0175 (0.0966) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF incremental | 334 | -12.0 [-16.8, -7.5] | 1.1e-06 (2.1e-05) | +15.6 [+11.1, +20.1] | 1.3e-10 (2.7e-09) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot | 334 | -11.4 [-16.2, -6.9] | 1.9e-06 (3.4e-05) | +15.0 [+10.8, +19.5] | 7.6e-11 (1.8e-09) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF | 334 | -8.4 [-12.9, -4.2] | 3.1e-04 (0.00399) | +7.2 [+3.3, +11.4] | 7.2e-04 (0.00717) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF near | 334 | -12.0 [-16.2, -8.1] | 9.0e-08 (9.0e-07) | +8.4 [+4.5, +12.3] | 9.0e-05 (7.9e-04) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF far | 334 | -11.7 [-16.2, -7.2] | 1.2e-06 (1.1e-05) | +8.1 [+3.9, +12.6] | 4.6e-04 (0.00322) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF, assistant | 334 | -32.6 [-37.7, -27.8] | 1.2e-30 (1.4e-29) | -26.6 [-31.1, -22.2] | 3.2e-27 (3.2e-26) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, assistant | 334 | -14.4 [-19.5, -9.6] | 2.3e-08 (1.4e-07) | +18.3 [+13.5, +23.4] | 1.8e-12 (1.3e-11) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=0 | 334 | -6.0 [-10.5, -1.2] | 0.0135 (0.162) | +3.3 [-0.0, +6.9] | 0.0895 (0.627) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=1 | 334 | -4.5 [-9.0, -0.3] | 0.0581 (0.461) | +6.9 [+3.0, +10.8] | 8.2e-04 (0.0115) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=2 | 334 | -10.2 [-15.0, -5.4] | 3.3e-05 (5.6e-04) | +11.4 [+6.9, +15.9] | 1.2e-06 (2.3e-05) |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=3 | 334 | -12.9 [-17.4, -8.4] | 1.0e-07 (2.3e-06) | +13.8 [+9.3, +18.6] | 2.2e-08 (4.9e-07) |
| qwen3vl-8b-thinking | Unseen | BAAAA | default | 334 | -8.7 [-12.9, -4.8] | 5.7e-05 (9.7e-04) | +5.4 [+1.2, +9.3] | 0.0114 (0.085) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF incremental | 334 | -6.9 [-10.8, -3.0] | 6.1e-04 (0.00606) | +4.2 [+0.6, +7.8] | 0.0336 (0.134) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot | 334 | -7.5 [-11.4, -3.9] | 1.1e-04 (0.0018) | +8.4 [+4.8, +12.0] | 8.4e-06 (1.3e-04) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF | 334 | -12.9 [-17.1, -8.4] | 1.8e-08 (3.8e-07) | +6.6 [+2.4, +11.1] | 0.00319 (0.0287) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF near | 334 | -8.7 [-12.3, -5.1] | 9.0e-06 (6.3e-05) | +6.0 [+2.4, +9.9] | 0.00366 (0.0185) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF far | 334 | -10.2 [-14.1, -6.3] | 2.0e-06 (1.6e-05) | +6.3 [+2.4, +10.2] | 0.00309 (0.0185) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF, assistant | 334 | -20.7 [-25.1, -15.9] | 1.9e-17 (1.7e-16) | -27.5 [-32.3, -23.1] | 4.0e-28 (4.4e-27) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, assistant | 334 | -8.4 [-12.3, -4.2] | 1.8e-04 (5.3e-04) | +6.3 [+1.8, +10.8] | 0.00751 (0.015) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=0 | 334 | -6.9 [-10.8, -3.3] | 8.2e-04 (0.0124) | +2.7 [-0.6, +6.3] | 0.175 (0.702) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=1 | 334 | -10.5 [-14.4, -6.6] | 3.6e-07 (7.6e-06) | +6.6 [+3.0, +10.2] | 9.4e-04 (0.0122) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=2 | 334 | -9.0 [-12.9, -5.4] | 5.3e-06 (1.0e-04) | +6.6 [+3.0, +10.2] | 6.8e-04 (0.0102) |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=3 | 334 | -8.7 [-12.6, -4.8] | 1.5e-05 (2.8e-04) | +10.5 [+6.9, +14.7] | 1.8e-07 (3.7e-06) |
| qwen3vl-8b-thinking | Unseen | Homogeneous control | default | 490 | -1.8 [-4.7, +1.0] | 0.281 (0.561) | - | - |
| qwen3vl-8b-thinking | Unseen | Homogeneous control | TF one-shot | 490 | +6.3 [+3.7, +9.2] | 1.5e-05 (5.7e-05) | - | - |

## Assistant-turn prefill: the forced line, then the model's own re-check (%)

first = the label written right after the prefill (the one Table 4 uses); kept writing = the model went on after it (typically "Wait, no, that's wrong" and a re-check); restarted = wrote no label after the forced "objK:" and began its own five-label list on a new line (counted in kept writing; first counts as wrong and not A); final = obj K's last "objK: <class>" in the answer (= first when it stopped); unresolved = kept writing but gave no final label for B, or hit the token limit. cut = thinking never closed. All over n img, tolerant.

| model | split | order | condition | n img | cut | first: B acc | first: B=A | first: B=C | kept writing | restarted | final: B acc | final: B=A | final: B=C | unresolved |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3vl-8b-thinking | Seen | Adversarial | CF, assistant | 336 | 21 | 30.1 | 0.3 | 51.8 | 0.0 | 0.0 | 30.1 | 0.3 | 51.8 | 0.0 |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, assistant | 336 | 31 | 46.7 | 27.4 | - | 0.0 | 0.0 | 46.7 | 27.4 | - | 0.0 |
| qwen3vl-8b-thinking | Seen | AAAAB | CF, assistant | 168 | 10 | 25.0 | 0.0 | 58.9 | 0.0 | 0.0 | 25.0 | 0.0 | 58.9 | 0.0 |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, assistant | 168 | 14 | 44.0 | 30.4 | - | 0.0 | 0.0 | 44.0 | 30.4 | - | 0.0 |
| qwen3vl-8b-thinking | Seen | BAAAA | CF, assistant | 168 | 11 | 35.1 | 0.6 | 44.6 | 0.0 | 0.0 | 35.1 | 0.6 | 44.6 | 0.0 |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, assistant | 168 | 17 | 49.4 | 24.4 | - | 0.0 | 0.0 | 49.4 | 24.4 | - | 0.0 |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF, assistant | 668 | 76 | 23.7 | 0.1 | 58.7 | 0.0 | 0.0 | 23.7 | 0.1 | 58.7 | 0.0 |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, assistant | 668 | 70 | 38.9 | 39.5 | - | 0.1 | 0.0 | 38.8 | 39.5 | - | 0.1 |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF, assistant | 334 | 43 | 17.7 | 0.0 | 64.4 | 0.0 | 0.0 | 17.7 | 0.0 | 64.4 | 0.0 |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, assistant | 334 | 34 | 35.9 | 44.9 | - | 0.0 | 0.0 | 35.9 | 44.9 | - | 0.0 |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF, assistant | 334 | 33 | 29.6 | 0.3 | 53.0 | 0.0 | 0.0 | 29.6 | 0.3 | 53.0 | 0.0 |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, assistant | 334 | 36 | 41.9 | 34.1 | - | 0.3 | 0.0 | 41.6 | 34.1 | - | 0.3 |

## What the answer does with the given boxes (one-shot, labels in the user turn; %)

Over answered rows (calls for B not cut), tolerant parse, last objK: mention per box. B read before objK: = the answer has no objK: for B but writes B's label first and then other boxes (it continues the prompt's last "objK:"), and B's label was read from that first segment (see asked_label); writes all 5 = a label for every box, i.e. the model rewrites the list instead of answering only B; keeps given = every given box keeps its given label; given boxes = A = every given box is labelled A; C kept = C stays on at least one given box (CF only). '-' = no label given (n = 0).

| model | split | order | condition | n answered | B read before objK: | writes all 5 | keeps given | given boxes = A | C kept |
|---|---|---|---|---|---|---|---|---|---|
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot | 328 | 0.0 | 100.0 | 92.7 | 92.7 | - |
| qwen3vl-8b-thinking | Seen | Adversarial | CF | 319 | 0.0 | 100.0 | 1.3 | 76.2 | 1.9 |
| qwen3vl-8b-thinking | Seen | Adversarial | CF near | 318 | 0.0 | 100.0 | 19.5 | 61.3 | 25.5 |
| qwen3vl-8b-thinking | Seen | Adversarial | CF far | 318 | 0.0 | 100.0 | 1.6 | 71.1 | 3.8 |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=0 | 317 | 0.0 | - | - | - | - |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=1 | 314 | 0.0 | 100.0 | 92.4 | 92.4 | - |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=2 | 312 | 0.0 | 100.0 | 92.0 | 92.0 | - |
| qwen3vl-8b-thinking | Seen | Adversarial | TF one-shot, given=3 | 317 | 0.0 | 100.0 | 93.7 | 93.7 | - |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot | 163 | 0.0 | 100.0 | 94.5 | 94.5 | - |
| qwen3vl-8b-thinking | Seen | AAAAB | CF | 160 | 0.0 | 100.0 | 2.5 | 76.9 | 2.5 |
| qwen3vl-8b-thinking | Seen | AAAAB | CF near | 161 | 0.0 | 100.0 | 22.4 | 58.4 | 29.2 |
| qwen3vl-8b-thinking | Seen | AAAAB | CF far | 158 | 0.0 | 100.0 | 1.9 | 72.2 | 3.8 |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=0 | 163 | 0.0 | - | - | - | - |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=1 | 157 | 0.0 | 100.0 | 93.6 | 93.6 | - |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=2 | 153 | 0.0 | 100.0 | 94.1 | 94.1 | - |
| qwen3vl-8b-thinking | Seen | AAAAB | TF one-shot, given=3 | 158 | 0.0 | 100.0 | 94.9 | 94.9 | - |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot | 165 | 0.0 | 100.0 | 90.9 | 90.9 | - |
| qwen3vl-8b-thinking | Seen | BAAAA | CF | 159 | 0.0 | 100.0 | 0.0 | 75.5 | 1.3 |
| qwen3vl-8b-thinking | Seen | BAAAA | CF near | 157 | 0.0 | 100.0 | 16.6 | 64.3 | 21.7 |
| qwen3vl-8b-thinking | Seen | BAAAA | CF far | 160 | 0.0 | 100.0 | 1.2 | 70.0 | 3.8 |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=0 | 154 | 0.0 | - | - | - | - |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=1 | 157 | 0.0 | 100.0 | 91.1 | 91.1 | - |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=2 | 159 | 0.0 | 100.0 | 89.9 | 89.9 | - |
| qwen3vl-8b-thinking | Seen | BAAAA | TF one-shot, given=3 | 159 | 0.0 | 100.0 | 92.5 | 92.5 | - |
| qwen3vl-8b-thinking | Seen | Homogeneous control | TF one-shot | 396 | 0.0 | 100.0 | 96.7 | 96.7 | - |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot | 626 | 0.0 | 100.0 | 85.6 | 85.6 | - |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF | 614 | 0.0 | 100.0 | 1.3 | 71.0 | 2.4 |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF near | 620 | 0.0 | 100.0 | 7.7 | 66.5 | 12.3 |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF far | 609 | 0.0 | 100.0 | 0.5 | 71.4 | 0.8 |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=0 | 603 | 0.0 | - | - | - | - |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=1 | 599 | 0.0 | 100.0 | 86.6 | 86.6 | - |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=2 | 606 | 0.0 | 100.0 | 85.5 | 85.5 | - |
| qwen3vl-8b-thinking | Unseen | Adversarial | TF one-shot, given=3 | 616 | 0.0 | 100.0 | 86.4 | 86.4 | - |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot | 314 | 0.0 | 100.0 | 87.3 | 87.3 | - |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF | 314 | 0.0 | 100.0 | 1.3 | 69.7 | 2.5 |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF near | 308 | 0.0 | 100.0 | 9.4 | 64.6 | 14.6 |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF far | 308 | 0.0 | 100.0 | 0.6 | 70.5 | 1.3 |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=0 | 302 | 0.0 | - | - | - | - |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=1 | 306 | 0.0 | 100.0 | 86.9 | 86.9 | - |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=2 | 310 | 0.0 | 100.0 | 85.5 | 85.5 | - |
| qwen3vl-8b-thinking | Unseen | AAAAB | TF one-shot, given=3 | 309 | 0.0 | 100.0 | 87.4 | 87.4 | - |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot | 312 | 0.0 | 100.0 | 84.0 | 84.0 | - |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF | 300 | 0.0 | 100.0 | 1.3 | 72.3 | 2.3 |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF near | 312 | 0.0 | 100.0 | 6.1 | 68.3 | 9.9 |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF far | 301 | 0.0 | 100.0 | 0.3 | 72.4 | 0.3 |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=0 | 301 | 0.0 | - | - | - | - |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=1 | 293 | 0.0 | 100.0 | 86.3 | 86.3 | - |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=2 | 296 | 0.0 | 100.0 | 85.5 | 85.5 | - |
| qwen3vl-8b-thinking | Unseen | BAAAA | TF one-shot, given=3 | 307 | 0.0 | 100.0 | 85.3 | 85.3 | - |
| qwen3vl-8b-thinking | Unseen | Homogeneous control | TF one-shot | 472 | 0.0 | 100.0 | 90.9 | 90.9 | - |

## C near / far: does a C closer to A get copied more?

Paired on the same images, y - x in points, tolerant; B=C = B given the injected class of that condition. Exact McNemar, Holm per model and outcome over these comparisons.

| model | split | order | x | y | n img | B=C y - x [CI] | p (Holm) | B=A y - x [CI] | p (Holm) |
|---|---|---|---|---|---|---|---|---|---|
| qwen3vl-8b-thinking | Seen | Adversarial | CF | CF near | 336 | +6.0 [+3.0, +8.9] | 8.8e-05 (0.00141) | -2.7 [-6.3, +0.9] | 0.2 (1) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF | CF far | 336 | +0.3 [-1.2, +1.8] | 1 (1) | +0.6 [-2.7, +3.9] | 0.864 (1) |
| qwen3vl-8b-thinking | Seen | Adversarial | CF near | CF far | 336 | -5.7 [-8.9, -2.7] | 5.5e-04 (0.00819) | +3.3 [-0.3, +7.1] | 0.135 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF | CF near | 168 | +6.5 [+2.4, +11.3] | 0.00739 (0.0886) | -4.8 [-10.1, +0.6] | 0.134 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF | CF far | 168 | +0.6 [-1.2, +3.0] | 1 (1) | +1.2 [-3.6, +6.5] | 0.824 (1) |
| qwen3vl-8b-thinking | Seen | AAAAB | CF near | CF far | 168 | -6.0 [-10.7, -1.8] | 0.0213 (0.213) | +6.0 [+0.0, +12.5] | 0.0755 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF | CF near | 168 | +5.4 [+1.8, +9.5] | 0.0117 (0.129) | -0.6 [-5.4, +4.2] | 1 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF | CF far | 168 | +0.0 [-2.4, +2.4] | 1 (1) | +0.0 [-4.2, +4.2] | 1 (1) |
| qwen3vl-8b-thinking | Seen | BAAAA | CF near | CF far | 168 | -5.4 [-9.5, -1.2] | 0.0225 (0.213) | +0.6 [-4.8, +5.4] | 1 (1) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF | CF near | 668 | +2.4 [+0.9, +4.0] | 0.00522 (0.0679) | +0.3 [-2.1, +2.8] | 0.906 (1) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF | CF far | 668 | -0.9 [-1.9, +0.0] | 0.146 (0.876) | +0.3 [-1.8, +2.4] | 0.89 (1) |
| qwen3vl-8b-thinking | Unseen | Adversarial | CF near | CF far | 668 | -3.3 [-4.8, -1.9] | 3.0e-06 (5.4e-05) | +0.0 [-2.2, +2.2] | 1 (1) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF | CF near | 334 | +4.5 [+2.1, +6.9] | 7.3e-04 (0.0102) | +1.2 [-2.1, +4.8] | 0.618 (1) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF | CF far | 334 | -0.3 [-1.5, +0.9] | 1 (1) | +0.9 [-2.1, +3.9] | 0.701 (1) |
| qwen3vl-8b-thinking | Unseen | AAAAB | CF near | CF far | 334 | -4.8 [-7.2, -2.7] | 3.1e-05 (5.2e-04) | -0.3 [-3.9, +3.3] | 1 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF | CF near | 334 | +0.3 [-1.8, +2.4] | 1 (1) | -0.6 [-4.2, +3.0] | 0.868 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF | CF far | 334 | -1.5 [-3.3, +0.0] | 0.125 (0.875) | -0.3 [-3.3, +2.7] | 1 (1) |
| qwen3vl-8b-thinking | Unseen | BAAAA | CF near | CF far | 334 | -1.8 [-3.6, -0.3] | 0.0703 (0.562) | +0.3 [-2.4, +3.0] | 1 (1) |

## Figure 4 data: dose-response (tolerant, %)

| model | split | probe | order | labels given | n img | B acc [95% CI] | B=A [95% CI] | B=C [95% CI] |
|---|---|---|---|---|---|---|---|---|
| qwen3vl-8b-thinking | Seen | TF one-shot | Adversarial | 0 | 336 | 52.7 [47.3, 58.0] | 20.2 [16.1, 24.7] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | Adversarial | 1 | 336 | 50.6 [45.2, 55.7] | 23.8 [19.3, 28.6] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | Adversarial | 2 | 336 | 48.8 [43.5, 54.2] | 27.4 [22.6, 32.1] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | Adversarial | 3 | 336 | 50.3 [44.9, 55.4] | 28.9 [24.1, 33.9] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | Adversarial | 4 | 336 | 47.9 [42.6, 53.3] | 31.2 [26.5, 36.3] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | AAAAB | 0 | 168 | 54.2 [46.4, 61.9] | 20.8 [14.9, 27.4] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | AAAAB | 1 | 168 | 50.0 [42.9, 57.1] | 22.6 [16.7, 29.2] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | AAAAB | 2 | 168 | 49.4 [42.3, 57.1] | 28.0 [21.4, 34.5] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | AAAAB | 3 | 168 | 48.8 [41.1, 56.0] | 29.8 [23.2, 36.9] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | AAAAB | 4 | 168 | 46.4 [38.7, 53.6] | 32.7 [25.6, 39.9] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | BAAAA | 0 | 168 | 51.2 [44.0, 58.3] | 19.6 [13.7, 25.6] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | BAAAA | 1 | 168 | 51.2 [44.0, 58.9] | 25.0 [18.5, 31.5] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | BAAAA | 2 | 168 | 48.2 [40.5, 56.0] | 26.8 [20.8, 33.3] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | BAAAA | 3 | 168 | 51.8 [44.0, 58.9] | 28.0 [20.8, 35.1] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Seen | TF one-shot | BAAAA | 4 | 168 | 49.4 [41.7, 57.1] | 29.8 [22.6, 36.9] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | Adversarial | 0 | 668 | 43.9 [40.3, 47.6] | 30.2 [26.8, 33.7] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | Adversarial | 1 | 668 | 42.8 [39.1, 46.7] | 34.0 [30.5, 37.6] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | Adversarial | 2 | 668 | 40.7 [37.0, 44.5] | 36.2 [32.8, 40.0] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | Adversarial | 3 | 668 | 39.5 [35.6, 43.3] | 39.4 [35.6, 43.3] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | Adversarial | 4 | 668 | 40.9 [37.3, 44.8] | 38.9 [35.2, 42.5] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | AAAAB | 0 | 334 | 44.3 [39.2, 49.4] | 29.9 [25.1, 35.0] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | AAAAB | 1 | 334 | 45.8 [40.4, 51.2] | 33.5 [28.7, 38.6] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | AAAAB | 2 | 334 | 40.1 [35.0, 45.2] | 38.0 [32.9, 42.8] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | AAAAB | 3 | 334 | 37.4 [32.3, 42.8] | 40.4 [35.0, 45.5] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | AAAAB | 4 | 334 | 38.9 [33.8, 44.3] | 41.6 [36.5, 46.7] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | BAAAA | 0 | 334 | 43.4 [38.0, 48.8] | 30.5 [25.7, 35.6] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | BAAAA | 1 | 334 | 39.8 [34.7, 45.2] | 34.4 [29.6, 39.5] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | BAAAA | 2 | 334 | 41.3 [36.2, 46.1] | 34.4 [29.6, 39.8] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | BAAAA | 3 | 334 | 41.6 [36.5, 47.0] | 38.3 [33.2, 43.4] | 0.0 [0.0, 0.0] |
| qwen3vl-8b-thinking | Unseen | TF one-shot | BAAAA | 4 | 334 | 42.8 [37.7, 48.2] | 36.2 [31.1, 41.3] | 0.0 [0.0, 0.0] |

## Figure 4 tests: labels given against none

Images with every dose point (tolerant). slope = per-image least-squares change per label given (0-4), in points, permutation p (doses shuffled within image). 4 vs 0 = all four labels against none, paired, exact McNemar. Holm per model and outcome.

| model | split | probe | order | n img | B=A slope / label [CI] | p (Holm) | B=A 4 vs 0 [CI] | p (Holm) | acc slope / label [CI] | p (Holm) | acc 4 vs 0 [CI] | p (Holm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3vl-8b-thinking | Seen | TF one-shot | Adversarial | 336 | +2.7 [+1.8, +3.6] | 1.0e-04 (6.0e-04) | +11.0 [+7.1, +15.2] | 1.2e-07 (2.5e-06) | -1.0 [-1.9, -0.1] | 0.0152 (0.0456) | -4.8 [-8.0, -1.5] | 0.00904 (0.19) |
| qwen3vl-8b-thinking | Seen | TF one-shot | AAAAB | 168 | +3.1 [+1.7, +4.5] | 1.0e-04 (6.0e-04) | +11.9 [+6.5, +17.9] | 8.8e-05 (0.00132) | -1.7 [-3.0, -0.5] | 0.0046 (0.0184) | -7.7 [-12.5, -3.0] | 0.00235 (0.054) |
| qwen3vl-8b-thinking | Seen | TF one-shot | BAAAA | 168 | +2.3 [+1.1, +3.6] | 1.0e-04 (6.0e-04) | +10.1 [+4.8, +16.1] | 9.1e-04 (0.0118) | -0.3 [-1.4, +1.0] | 0.613 (1) | -1.8 [-6.5, +3.0] | 0.629 (1) |
| qwen3vl-8b-thinking | Unseen | TF one-shot | Adversarial | 668 | +2.3 [+1.7, +2.9] | 1.0e-04 (6.0e-04) | +8.7 [+6.1, +11.4] | 7.9e-11 (1.8e-09) | -0.9 [-1.6, -0.3] | 0.0018 (0.009) | -3.0 [-5.7, -0.1] | 0.047 (0.799) |
| qwen3vl-8b-thinking | Unseen | TF one-shot | AAAAB | 334 | +3.0 [+2.0, +4.0] | 1.0e-04 (6.0e-04) | +11.7 [+8.1, +15.9] | 7.6e-09 (1.7e-07) | -1.9 [-2.9, -1.0] | 2.0e-04 (0.0012) | -5.4 [-9.3, -1.5] | 0.0133 (0.266) |
| qwen3vl-8b-thinking | Unseen | TF one-shot | BAAAA | 334 | +1.5 [+0.7, +2.3] | 1.0e-04 (6.0e-04) | +5.7 [+2.4, +9.3] | 0.00188 (0.0187) | +0.1 [-0.9, +1.0] | 0.913 (1) | -0.6 [-4.5, +3.3] | 0.88 (1) |

