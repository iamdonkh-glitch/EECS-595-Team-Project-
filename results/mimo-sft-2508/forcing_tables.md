# RQ2 forcing probes

Files (24): rq1_mimo-sft-2508_adversarial_default_train.jsonl, rq1_mimo-sft-2508_adversarial_default_validation.jsonl, rq1_mimo-sft-2508_adversarial_single_train.jsonl, rq1_mimo-sft-2508_adversarial_single_validation.jsonl, rq1_mimo-sft-2508_default_train.jsonl, rq1_mimo-sft-2508_default_validation.jsonl, rq1_mimo-sft-2508_single_train.jsonl, rq1_mimo-sft-2508_single_validation.jsonl, forcing_mimo-sft-2508_cf_train.jsonl, forcing_mimo-sft-2508_cf_validation.jsonl, forcing_mimo-sft-2508_tf-incremental_train.jsonl, forcing_mimo-sft-2508_tf-incremental_validation.jsonl, forcing_mimo-sft-2508_tf-oneshot_train.jsonl, forcing_mimo-sft-2508_tf-oneshot_validation.jsonl, forcing_dose_mimo-sft-2508_train.jsonl, forcing_dose_mimo-sft-2508_validation.jsonl, forcing_place_mimo-sft-2508_train.jsonl, forcing_place_mimo-sft-2508_validation.jsonl, forcing_homog_mimo-sft-2508_train.jsonl, forcing_homog_mimo-sft-2508_validation.jsonl, forcing_cfnear_mimo-sft-2508_train.jsonl, forcing_cfnear_mimo-sft-2508_validation.jsonl, forcing_cffar_mimo-sft-2508_train.jsonl, forcing_cffar_mimo-sft-2508_validation.jsonl

## Table 4: the odd object B under each condition (%)

B acc = B named correctly; B=A = B given the class of the other four (inertia); B=C = B given the counterfactual class. Tolerant parse, strict in parentheses. cut = calls for B at the token limit (scored wrong). vs default = paired on the same images, y - x in points; p = exact McNemar, Holm over the model's comparisons in the same probe family (core = single, TF incremental, TF one-shot, CF; dose = given=0-3; placement = assistant; C near/far; Homogeneous control).

| model | split | order | condition | n img | cut | B acc [95% CI] | B=A [95% CI] | B=C | acc vs default [CI] | p (Holm) | B=A vs default [CI] | p (Holm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | Seen | Adversarial | single | 336 | 5 | 58.3 (58.3) [52.7, 63.4] | 11.9 (11.9) [8.6, 15.5] | - | +6.8 [+2.1, +11.6] | 0.00592 (0.0888) | -11.9 [-16.1, -8.0] | 2.3e-08 (4.4e-07) |
| mimo-sft-2508 | Seen | Adversarial | default | 336 | 8 | 51.5 (51.5) [46.1, 56.8] | 23.8 (24.1) [19.3, 28.6] | - | - | - | - | - |
| mimo-sft-2508 | Seen | Adversarial | TF incremental | 336 | 7 | 44.9 (44.0) [39.6, 50.3] | 33.3 (31.8) [28.6, 38.7] | - | -6.5 [-10.7, -2.4] | 0.0026 (0.0442) | +9.5 [+5.4, +13.4] | 1.4e-05 (2.1e-04) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot | 336 | 5 | 47.0 (47.0) [41.7, 52.4] | 33.3 (33.3) [28.3, 38.1] | - | -4.5 [-8.6, -0.3] | 0.0627 (0.502) | +9.5 [+4.8, +14.3] | 1.0e-04 (0.00112) |
| mimo-sft-2508 | Seen | Adversarial | CF | 336 | 7 | 46.4 (46.4) [41.1, 51.8] | 28.0 (28.0) [23.2, 32.7] | 1.2 (1.2) | -5.1 [-8.9, -1.2] | 0.0186 (0.223) | +4.2 [+0.6, +7.7] | 0.0336 (0.235) |
| mimo-sft-2508 | Seen | Adversarial | CF near | 336 | 4 | 48.8 (48.8) [43.5, 53.9] | 25.3 (25.3) [20.8, 30.1] | 5.4 (5.4) | -2.7 [-6.8, +1.5] | 0.272 (1) | +1.5 [-2.4, +5.4] | 0.533 (1) |
| mimo-sft-2508 | Seen | Adversarial | CF far | 336 | 3 | 48.8 (48.8) [43.5, 54.2] | 28.6 (28.6) [23.8, 33.6] | 0.9 (0.9) | -2.7 [-6.5, +1.5] | 0.253 (1) | +4.8 [+1.2, +8.3] | 0.0113 (0.0793) |
| mimo-sft-2508 | Seen | Adversarial | CF, assistant | 336 | 5 | 15.5 (15.5) [11.6, 19.3] | 0.0 (0.0) [0.0, 0.0] | 79.8 (79.8) | -36.0 [-41.4, -30.4] | 3.3e-32 (3.3e-31) | -23.8 [-28.6, -19.3] | 1.7e-24 (1.5e-23) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, assistant | 336 | 10 | 46.1 (46.1) [41.1, 51.8] | 31.5 (31.5) [26.5, 36.3] | - | -5.4 [-8.6, -2.4] | 9.1e-04 (0.00456) | +7.7 [+4.2, +11.3] | 4.2e-05 (1.7e-04) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=0 | 336 | 9 | 53.0 (53.0) [47.9, 58.3] | 21.4 (21.4) [17.3, 25.9] | - | +1.5 [-1.5, +4.8] | 0.458 (1) | -2.4 [-5.4, +0.6] | 0.169 (1) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=1 | 336 | 3 | 53.9 (53.9) [48.5, 59.2] | 22.0 (22.0) [17.9, 26.5] | - | +2.4 [-1.2, +6.0] | 0.268 (1) | -1.8 [-5.4, +1.8] | 0.392 (1) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=2 | 336 | 5 | 53.9 (53.9) [48.8, 58.9] | 22.9 (22.9) [18.5, 27.4] | - | +2.4 [-1.8, +6.3] | 0.302 (1) | -0.9 [-4.5, +2.7] | 0.736 (1) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=3 | 336 | 5 | 50.0 (50.0) [44.9, 55.1] | 27.1 (27.1) [22.3, 31.8] | - | -1.5 [-6.0, +2.7] | 0.576 (1) | +3.3 [-0.6, +7.1] | 0.126 (1) |
| mimo-sft-2508 | Seen | AAAAB | single | 168 | 3 | 58.3 (58.3) [50.6, 65.5] | 11.9 (11.9) [7.1, 16.7] | - | +8.3 [+1.2, +15.5] | 0.0336 (0.302) | -14.3 [-20.8, -8.3] | 1.9e-05 (2.7e-04) |
| mimo-sft-2508 | Seen | AAAAB | default | 168 | 3 | 50.0 (50.0) [42.3, 57.7] | 26.2 (26.8) [19.6, 33.3] | - | - | - | - | - |
| mimo-sft-2508 | Seen | AAAAB | TF incremental | 168 | 1 | 36.9 (35.1) [29.8, 44.0] | 45.2 (42.3) [38.1, 52.4] | - | -13.1 [-20.2, -6.5] | 6.8e-04 (0.0122) | +19.0 [+12.5, +26.2] | 4.4e-07 (7.1e-06) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot | 168 | 2 | 39.9 (39.9) [32.7, 47.0] | 42.9 (42.9) [35.1, 50.6] | - | -10.1 [-17.3, -3.0] | 0.00948 (0.133) | +16.7 [+9.5, +23.8] | 2.5e-05 (3.3e-04) |
| mimo-sft-2508 | Seen | AAAAB | CF | 168 | 2 | 41.7 (41.7) [34.5, 49.4] | 34.5 (34.5) [27.4, 41.7] | 2.4 (2.4) | -8.3 [-14.9, -1.8] | 0.0201 (0.223) | +8.3 [+3.0, +13.7] | 0.00661 (0.0529) |
| mimo-sft-2508 | Seen | AAAAB | CF near | 168 | 2 | 42.9 (42.9) [35.7, 50.6] | 29.2 (29.2) [22.0, 35.7] | 8.9 (8.9) | -7.1 [-13.7, +0.0] | 0.0576 (0.461) | +3.0 [-3.6, +8.9] | 0.442 (1) |
| mimo-sft-2508 | Seen | AAAAB | CF far | 168 | 1 | 47.0 (47.0) [39.3, 54.2] | 34.5 (34.5) [27.4, 41.7] | 0.6 (0.6) | -3.0 [-9.5, +3.6] | 0.473 (1) | +8.3 [+3.6, +13.7] | 0.00434 (0.0391) |
| mimo-sft-2508 | Seen | AAAAB | CF, assistant | 168 | 2 | 20.2 (20.2) [14.3, 26.2] | 0.0 (0.0) [0.0, 0.0] | 75.0 (75.0) | -29.8 [-36.9, -22.0] | 8.1e-13 (5.7e-12) | -26.2 [-32.7, -19.6] | 1.1e-13 (9.1e-13) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, assistant | 168 | 2 | 43.5 (43.5) [35.7, 51.2] | 35.7 (35.7) [28.6, 43.5] | - | -6.5 [-11.9, -1.8] | 0.0192 (0.0576) | +9.5 [+4.2, +14.9] | 8.6e-04 (0.00257) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=0 | 168 | 5 | 52.4 (52.4) [44.6, 60.1] | 21.4 (21.4) [15.5, 28.0] | - | +2.4 [-2.4, +7.1] | 0.454 (1) | -4.8 [-9.5, -0.6] | 0.0574 (1) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=1 | 168 | 2 | 53.6 (53.6) [46.4, 60.7] | 23.8 (23.8) [17.9, 30.4] | - | +3.6 [-1.8, +8.9] | 0.307 (1) | -2.4 [-7.7, +2.4] | 0.481 (1) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=2 | 168 | 1 | 54.8 (54.8) [47.0, 62.5] | 24.4 (24.4) [18.5, 31.0] | - | +4.8 [-1.8, +11.3] | 0.215 (1) | -1.8 [-6.6, +3.0] | 0.648 (1) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=3 | 168 | 1 | 46.4 (46.4) [39.3, 54.2] | 32.1 (32.1) [25.0, 39.3] | - | -3.6 [-10.1, +3.0] | 0.392 (1) | +6.0 [+0.0, +12.5] | 0.0987 (1) |
| mimo-sft-2508 | Seen | BAAAA | single | 168 | 2 | 58.3 (58.3) [51.2, 65.5] | 11.9 (11.9) [7.1, 16.7] | - | +5.4 [-0.6, +11.3] | 0.122 (0.855) | -9.5 [-14.9, -4.8] | 8.6e-04 (0.0077) |
| mimo-sft-2508 | Seen | BAAAA | default | 168 | 5 | 53.0 (53.0) [45.8, 60.1] | 21.4 (21.4) [15.5, 28.0] | - | - | - | - | - |
| mimo-sft-2508 | Seen | BAAAA | TF incremental | 168 | 6 | 53.0 (53.0) [45.2, 60.1] | 21.4 (21.4) [15.5, 27.4] | - | +0.0 [-3.6, +3.6] | 1 (1) | +0.0 [-4.2, +4.2] | 1 (1) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot | 168 | 3 | 54.2 (54.2) [46.4, 61.9] | 23.8 (23.8) [17.9, 30.4] | - | +1.2 [-3.6, +6.0] | 0.815 (1) | +2.4 [-3.0, +7.7] | 0.523 (1) |
| mimo-sft-2508 | Seen | BAAAA | CF | 168 | 5 | 51.2 (51.2) [44.0, 58.3] | 21.4 (21.4) [15.5, 27.4] | 0.0 (0.0) | -1.8 [-6.5, +3.0] | 0.607 (1) | +0.0 [-4.2, +4.2] | 1 (1) |
| mimo-sft-2508 | Seen | BAAAA | CF near | 168 | 2 | 54.8 (54.8) [47.0, 61.9] | 21.4 (21.4) [15.5, 28.6] | 1.8 (1.8) | +1.8 [-3.6, +7.1] | 0.648 (1) | +0.0 [-4.2, +4.2] | 1 (1) |
| mimo-sft-2508 | Seen | BAAAA | CF far | 168 | 2 | 50.6 (50.6) [42.9, 57.7] | 22.6 (22.6) [16.7, 28.6] | 1.2 (1.2) | -2.4 [-7.1, +2.4] | 0.481 (1) | +1.2 [-3.0, +5.4] | 0.791 (1) |
| mimo-sft-2508 | Seen | BAAAA | CF, assistant | 168 | 3 | 10.7 (10.7) [6.0, 15.5] | 0.0 (0.0) [0.0, 0.0] | 84.5 (84.5) | -42.3 [-49.4, -35.1] | 1.6e-20 (1.3e-19) | -21.4 [-28.0, -16.1] | 2.9e-11 (2.0e-10) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, assistant | 168 | 8 | 48.8 (48.8) [41.7, 56.5] | 27.4 (27.4) [20.8, 34.5] | - | -4.2 [-7.7, -1.2] | 0.0391 (0.0781) | +6.0 [+1.2, +11.3] | 0.0309 (0.0309) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=0 | 168 | 4 | 53.6 (53.6) [46.4, 61.3] | 21.4 (21.4) [15.5, 28.0] | - | +0.6 [-3.6, +4.8] | 1 (1) | +0.0 [-4.2, +4.2] | 1 (1) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=1 | 168 | 1 | 54.2 (54.2) [46.4, 61.3] | 20.2 (20.2) [14.3, 26.8] | - | +1.2 [-3.6, +6.0] | 0.804 (1) | -1.2 [-6.0, +3.6] | 0.804 (1) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=2 | 168 | 4 | 53.0 (53.0) [45.2, 60.7] | 21.4 (21.4) [15.5, 28.0] | - | +0.0 [-4.8, +4.2] | 1 (1) | +0.0 [-4.2, +4.8] | 1 (1) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=3 | 168 | 4 | 53.6 (53.6) [45.8, 61.3] | 22.0 (22.0) [16.1, 28.6] | - | +0.6 [-4.2, +5.4] | 1 (1) | +0.6 [-3.6, +4.8] | 1 (1) |
| mimo-sft-2508 | Seen | Homogeneous control | single | 400 | 1 | 84.2 (84.2) [80.8, 87.8] | - | - | -0.8 [-4.2, +3.0] | 0.788 (0.788) | - | - |
| mimo-sft-2508 | Seen | Homogeneous control | default | 400 | 5 | 85.0 (85.0) [81.5, 88.5] | - | - | - | - | - | - |
| mimo-sft-2508 | Seen | Homogeneous control | TF one-shot | 400 | 1 | 95.2 (95.2) [93.0, 97.2] | - | - | +10.2 [+7.2, +13.2] | 8.2e-10 (3.3e-09) | - | - |
| mimo-sft-2508 | Unseen | Adversarial | single | 668 | 12 | 55.2 (55.2) [51.6, 59.3] | 18.4 (18.3) [15.7, 21.6] | - | +13.2 [+9.7, +16.6] | 5.3e-13 (1.3e-11) | -15.7 [-18.9, -12.4] | 9.1e-21 (2.2e-19) |
| mimo-sft-2508 | Unseen | Adversarial | default | 668 | 23 | 42.1 (42.1) [38.5, 45.8] | 34.1 (34.1) [30.7, 37.7] | - | - | - | - | - |
| mimo-sft-2508 | Unseen | Adversarial | TF incremental | 668 | 22 | 36.5 (35.5) [32.8, 40.1] | 42.1 (40.7) [38.2, 45.8] | - | -5.5 [-8.4, -2.7] | 3.0e-04 (0.00562) | +7.9 [+5.1, +10.9] | 1.2e-07 (2.0e-06) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot | 668 | 9 | 37.4 (37.4) [33.7, 41.0] | 43.0 (43.0) [39.1, 46.6] | - | -4.6 [-7.8, -1.6] | 0.00322 (0.0515) | +8.8 [+6.0, +11.8] | 8.6e-09 (1.7e-07) |
| mimo-sft-2508 | Unseen | Adversarial | CF | 668 | 19 | 38.2 (38.2) [34.6, 41.8] | 39.2 (39.2) [35.6, 43.0] | 1.2 (1.2) | -3.9 [-6.9, -0.9] | 0.0157 (0.205) | +5.1 [+2.2, +7.8] | 6.7e-04 (0.00675) |
| mimo-sft-2508 | Unseen | Adversarial | CF near | 668 | 14 | 36.2 (36.2) [32.8, 40.0] | 38.3 (38.3) [34.6, 42.1] | 4.9 (4.9) | -5.8 [-9.1, -3.0] | 2.4e-04 (0.00261) | +4.2 [+1.0, +7.3] | 0.00972 (0.0778) |
| mimo-sft-2508 | Unseen | Adversarial | CF far | 668 | 18 | 37.9 (37.9) [34.3, 41.6] | 40.3 (40.3) [36.2, 43.9] | 1.0 (1.0) | -4.2 [-7.3, -1.2] | 0.00972 (0.0875) | +6.1 [+3.3, +9.0] | 3.8e-05 (4.6e-04) |
| mimo-sft-2508 | Unseen | Adversarial | CF, assistant | 668 | 34 | 9.1 (9.1) [7.2, 11.2] | 0.4 (0.4) [0.0, 1.0] | 82.8 (82.8) | -32.9 [-36.5, -29.5] | 1.9e-63 (2.2e-62) | -33.7 [-37.4, -30.2] | 3.7e-68 (4.5e-67) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, assistant | 668 | 26 | 37.7 (37.7) [34.0, 41.3] | 44.6 (44.6) [40.7, 48.2] | - | -4.3 [-7.0, -1.6] | 0.00147 (0.00586) | +10.5 [+7.3, +13.6] | 3.8e-10 (2.3e-09) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=0 | 668 | 27 | 43.1 (43.1) [39.5, 46.9] | 32.6 (32.6) [29.0, 36.1] | - | +1.0 [-1.8, +3.7] | 0.515 (1) | -1.5 [-3.9, +1.0] | 0.289 (1) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=1 | 668 | 27 | 42.4 (42.4) [38.6, 45.8] | 35.2 (35.2) [31.6, 38.8] | - | +0.3 [-2.4, +3.1] | 0.917 (1) | +1.0 [-1.6, +3.7] | 0.515 (1) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=2 | 668 | 28 | 40.3 (40.3) [36.4, 44.2] | 37.1 (37.1) [33.5, 40.6] | - | -1.8 [-4.8, +1.0] | 0.266 (1) | +3.0 [+0.3, +5.8] | 0.0399 (0.837) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=3 | 668 | 16 | 39.2 (39.2) [35.5, 43.0] | 41.0 (41.0) [37.1, 44.9] | - | -2.8 [-5.8, +0.2] | 0.0728 (1) | +6.9 [+4.2, +9.7] | 2.2e-06 (5.1e-05) |
| mimo-sft-2508 | Unseen | AAAAB | single | 334 | 7 | 56.0 (56.0) [50.9, 61.4] | 15.9 (15.9) [12.0, 19.8] | - | +15.3 [+10.2, +20.7] | 1.4e-08 (3.2e-07) | -18.3 [-22.8, -13.8] | 1.2e-14 (2.7e-13) |
| mimo-sft-2508 | Unseen | AAAAB | default | 334 | 13 | 40.7 (40.7) [35.6, 46.4] | 34.1 (34.1) [29.3, 39.2] | - | - | - | - | - |
| mimo-sft-2508 | Unseen | AAAAB | TF incremental | 334 | 4 | 30.5 (28.4) [25.7, 35.9] | 51.2 (48.5) [46.1, 56.6] | - | -10.2 [-14.7, -5.7] | 3.3e-05 (7.0e-04) | +17.1 [+12.6, +21.6] | 1.3e-12 (2.8e-11) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot | 334 | 1 | 30.8 (30.8) [25.7, 35.9] | 51.5 (51.5) [46.1, 56.6] | - | -9.9 [-14.7, -5.4] | 5.1e-05 (0.00102) | +17.4 [+12.9, +21.9] | 1.8e-12 (3.8e-11) |
| mimo-sft-2508 | Unseen | AAAAB | CF | 334 | 6 | 35.0 (35.0) [30.2, 40.1] | 43.1 (43.1) [38.0, 48.2] | 1.8 (1.8) | -5.7 [-10.5, -1.2] | 0.0226 (0.226) | +9.0 [+4.5, +13.2] | 7.3e-05 (8.8e-04) |
| mimo-sft-2508 | Unseen | AAAAB | CF near | 334 | 5 | 29.9 (29.9) [25.1, 35.0] | 43.4 (43.4) [38.3, 48.5] | 6.9 (6.9) | -10.8 [-15.6, -6.3] | 1.0e-05 (1.2e-04) | +9.3 [+4.8, +13.8] | 2.4e-04 (0.00244) |
| mimo-sft-2508 | Unseen | AAAAB | CF far | 334 | 8 | 33.8 (33.8) [29.0, 39.2] | 43.4 (43.4) [38.3, 48.8] | 1.8 (1.8) | -6.9 [-11.7, -1.8] | 0.00855 (0.0855) | +9.3 [+4.5, +13.8] | 8.8e-05 (9.7e-04) |
| mimo-sft-2508 | Unseen | AAAAB | CF, assistant | 334 | 21 | 11.1 (11.1) [7.8, 14.7] | 0.0 (0.0) [0.0, 0.0] | 79.0 (79.0) | -29.6 [-34.4, -24.6] | 8.0e-29 (7.2e-28) | -34.1 [-39.2, -29.3] | 9.6e-35 (1.1e-33) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, assistant | 334 | 15 | 32.3 (32.3) [27.5, 37.4] | 49.1 (49.1) [43.7, 54.8] | - | -8.4 [-12.3, -4.5] | 4.1e-05 (2.4e-04) | +15.0 [+10.2, +20.1] | 1.5e-09 (7.7e-09) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=0 | 334 | 15 | 42.2 (42.2) [37.1, 47.6] | 32.0 (32.0) [27.2, 37.1] | - | +1.5 [-2.4, +5.4] | 0.56 (1) | -2.1 [-5.7, +1.8] | 0.36 (1) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=1 | 334 | 13 | 39.8 (39.8) [34.4, 44.9] | 37.7 (37.7) [32.6, 42.8] | - | -0.9 [-5.1, +3.3] | 0.788 (1) | +3.6 [-0.6, +8.1] | 0.141 (1) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=2 | 334 | 13 | 38.0 (38.0) [32.6, 42.8] | 40.4 (40.4) [35.0, 45.8] | - | -2.7 [-6.9, +1.2] | 0.262 (1) | +6.3 [+2.4, +10.2] | 0.0038 (0.0836) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=3 | 334 | 6 | 33.2 (33.2) [28.4, 38.3] | 48.5 (48.5) [43.1, 53.9] | - | -7.5 [-11.7, -3.3] | 0.00126 (0.0303) | +14.4 [+10.2, +18.6] | 9.7e-11 (2.3e-09) |
| mimo-sft-2508 | Unseen | BAAAA | single | 334 | 5 | 54.5 (54.5) [49.7, 59.9] | 21.0 (20.7) [16.5, 25.4] | - | +11.1 [+6.3, +16.2] | 1.3e-05 (2.8e-04) | -13.2 [-18.0, -8.7] | 6.2e-08 (1.1e-06) |
| mimo-sft-2508 | Unseen | BAAAA | default | 334 | 10 | 43.4 (43.4) [38.3, 48.5] | 34.1 (34.1) [29.3, 39.5] | - | - | - | - | - |
| mimo-sft-2508 | Unseen | BAAAA | TF incremental | 334 | 18 | 42.5 (42.5) [37.4, 47.9] | 32.9 (32.9) [27.8, 37.7] | - | -0.9 [-4.2, +2.7] | 0.736 (1) | -1.2 [-4.5, +1.8] | 0.585 (1) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot | 334 | 8 | 44.0 (44.0) [38.6, 49.1] | 34.4 (34.4) [29.3, 39.5] | - | +0.6 [-3.0, +4.2] | 0.875 (1) | +0.3 [-3.0, +3.9] | 1 (1) |
| mimo-sft-2508 | Unseen | BAAAA | CF | 334 | 13 | 41.3 (41.3) [35.9, 46.4] | 35.3 (35.3) [30.2, 40.4] | 0.6 (0.6) | -2.1 [-6.0, +1.8] | 0.371 (1) | +1.2 [-2.7, +4.8] | 0.636 (1) |
| mimo-sft-2508 | Unseen | BAAAA | CF near | 334 | 9 | 42.5 (42.5) [37.1, 47.9] | 33.2 (33.2) [28.1, 38.3] | 3.0 (3.0) | -0.9 [-4.5, +2.7] | 0.761 (1) | -0.9 [-4.5, +2.7] | 0.755 (1) |
| mimo-sft-2508 | Unseen | BAAAA | CF far | 334 | 10 | 41.9 (41.9) [36.5, 47.3] | 37.1 (37.1) [31.7, 42.2] | 0.3 (0.3) | -1.5 [-5.1, +2.1] | 0.522 (1) | +3.0 [-0.6, +6.6] | 0.132 (0.795) |
| mimo-sft-2508 | Unseen | BAAAA | CF, assistant | 334 | 13 | 7.2 (7.2) [4.5, 9.9] | 0.9 (0.9) [0.0, 1.8] | 86.5 (86.5) | -36.2 [-41.3, -31.1] | 2.3e-35 (2.6e-34) | -33.2 [-38.6, -27.8] | 7.7e-34 (7.7e-33) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, assistant | 334 | 11 | 43.1 (43.1) [37.7, 48.2] | 40.1 (40.1) [34.7, 45.2] | - | -0.3 [-3.6, +3.0] | 1 (1) | +6.0 [+1.5, +10.5] | 0.0105 (0.0209) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=0 | 334 | 12 | 44.0 (44.0) [38.6, 49.1] | 33.2 (33.2) [28.4, 38.6] | - | +0.6 [-3.0, +3.9] | 0.871 (1) | -0.9 [-3.9, +2.1] | 0.711 (1) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=1 | 334 | 14 | 44.9 (44.9) [39.5, 50.6] | 32.6 (32.6) [27.8, 37.4] | - | +1.5 [-2.1, +5.1] | 0.511 (1) | -1.5 [-4.5, +1.5] | 0.458 (1) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=2 | 334 | 15 | 42.5 (42.5) [37.1, 47.9] | 33.8 (33.8) [28.4, 39.2] | - | -0.9 [-5.1, +3.0] | 0.771 (1) | -0.3 [-3.9, +3.3] | 1 (1) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=3 | 334 | 10 | 45.2 (45.2) [39.8, 50.6] | 33.5 (33.5) [28.1, 38.6] | - | +1.8 [-2.1, +5.7] | 0.451 (1) | -0.6 [-4.2, +2.7] | 0.864 (1) |
| mimo-sft-2508 | Unseen | Homogeneous control | single | 490 | 2 | 73.5 (73.5) [69.6, 77.3] | - | - | -7.6 [-11.2, -3.9] | 9.1e-05 (1.8e-04) | - | - |
| mimo-sft-2508 | Unseen | Homogeneous control | default | 490 | 12 | 81.0 (81.0) [77.6, 84.5] | - | - | - | - | - | - |
| mimo-sft-2508 | Unseen | Homogeneous control | TF one-shot | 490 | 1 | 88.2 (88.2) [85.3, 91.0] | - | - | +7.1 [+4.5, +9.8] | 7.9e-08 (2.4e-07) | - | - |

## Table 4, sensitivity: images where neither call for B hit the token limit

Same comparisons with default as Table 4 (tolerant, y - x in points, exact McNemar, Holm within the probe family), on the images where neither the condition's nor default's call for B was cut.

| model | split | order | condition | n img | acc vs default [CI] | p (Holm) | B=A vs default [CI] | p (Holm) |
|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | Seen | Adversarial | single | 323 | +5.9 [+1.2, +10.2] | 0.0183 (0.175) | -11.1 [-15.2, -7.1] | 2.1e-07 (3.8e-06) |
| mimo-sft-2508 | Seen | Adversarial | TF incremental | 323 | -7.4 [-11.5, -3.4] | 5.4e-04 (0.00857) | +9.9 [+5.9, +13.9] | 5.6e-06 (8.4e-05) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot | 325 | -5.5 [-9.8, -1.2] | 0.0175 (0.175) | +10.2 [+5.5, +14.8] | 3.8e-05 (4.9e-04) |
| mimo-sft-2508 | Seen | Adversarial | CF | 324 | -5.9 [-9.9, -2.2] | 0.0054 (0.0756) | +4.6 [+1.2, +8.0] | 0.0201 (0.141) |
| mimo-sft-2508 | Seen | Adversarial | CF near | 324 | -4.0 [-7.7, +0.3] | 0.0789 (0.553) | +1.9 [-1.9, +5.6] | 0.43 (1) |
| mimo-sft-2508 | Seen | Adversarial | CF far | 327 | -3.7 [-7.6, +0.3] | 0.0961 (0.577) | +4.9 [+1.2, +8.6] | 0.0113 (0.0906) |
| mimo-sft-2508 | Seen | Adversarial | CF, assistant | 326 | -37.1 [-42.3, -31.6] | 4.0e-33 (4.0e-32) | -24.2 [-28.8, -19.9] | 3.3e-24 (3.0e-23) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, assistant | 324 | -5.6 [-8.6, -2.8] | 2.8e-04 (0.00139) | +8.3 [+4.6, +12.0] | 1.4e-05 (5.7e-05) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=0 | 320 | +1.9 [-1.2, +5.0] | 0.307 (1) | -2.2 [-5.3, +0.6] | 0.21 (1) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=1 | 327 | +2.1 [-1.5, +5.8] | 0.324 (1) | -2.4 [-5.8, +0.9] | 0.215 (1) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=2 | 325 | +2.2 [-1.5, +5.8] | 0.337 (1) | -1.2 [-4.9, +2.2] | 0.608 (1) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=3 | 323 | -1.5 [-5.9, +2.5] | 0.551 (1) | +3.1 [-0.9, +7.1] | 0.164 (1) |
| mimo-sft-2508 | Seen | AAAAB | single | 162 | +7.4 [+0.6, +14.8] | 0.0576 (0.461) | -13.6 [-19.8, -7.4] | 5.9e-05 (7.1e-04) |
| mimo-sft-2508 | Seen | AAAAB | TF incremental | 164 | -14.0 [-21.3, -7.3] | 1.9e-04 (0.00363) | +18.9 [+11.6, +25.6] | 7.8e-07 (1.3e-05) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot | 163 | -11.0 [-18.4, -3.7] | 0.00393 (0.059) | +17.2 [+9.8, +25.2] | 1.5e-05 (2.1e-04) |
| mimo-sft-2508 | Seen | AAAAB | CF | 164 | -9.1 [-15.9, -2.4] | 0.0107 (0.117) | +8.5 [+2.4, +14.0] | 0.00661 (0.0529) |
| mimo-sft-2508 | Seen | AAAAB | CF near | 163 | -8.6 [-15.3, -2.4] | 0.0161 (0.129) | +3.1 [-3.1, +9.2] | 0.442 (1) |
| mimo-sft-2508 | Seen | AAAAB | CF far | 165 | -4.2 [-10.9, +2.4] | 0.265 (1) | +8.5 [+3.0, +13.9] | 0.00434 (0.0391) |
| mimo-sft-2508 | Seen | AAAAB | CF, assistant | 164 | -30.5 [-37.8, -23.2] | 1.6e-13 (1.2e-12) | -26.8 [-34.1, -20.1] | 1.1e-13 (9.1e-13) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, assistant | 164 | -7.3 [-12.2, -3.0] | 0.00418 (0.0125) | +9.8 [+4.3, +15.2] | 8.6e-04 (0.00257) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=0 | 161 | +3.1 [-1.2, +7.5] | 0.267 (1) | -4.3 [-8.7, +0.0] | 0.0923 (1) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=1 | 164 | +3.7 [-1.8, +9.1] | 0.286 (1) | -3.0 [-7.9, +1.8] | 0.332 (1) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=2 | 164 | +3.7 [-2.4, +9.8] | 0.345 (1) | -1.8 [-7.3, +3.7] | 0.648 (1) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=3 | 164 | -4.3 [-10.4, +1.8] | 0.281 (1) | +6.1 [-0.0, +12.8] | 0.0987 (1) |
| mimo-sft-2508 | Seen | BAAAA | single | 161 | +4.3 [-1.9, +10.6] | 0.23 (1) | -8.7 [-13.7, -3.7] | 0.00258 (0.0232) |
| mimo-sft-2508 | Seen | BAAAA | TF incremental | 159 | -0.6 [-4.4, +3.1] | 1 (1) | +0.6 [-3.1, +4.4] | 1 (1) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot | 162 | +0.0 [-4.9, +4.9] | 1 (1) | +3.1 [-2.5, +8.6] | 0.383 (1) |
| mimo-sft-2508 | Seen | BAAAA | CF | 160 | -2.5 [-6.2, +1.9] | 0.388 (1) | +0.6 [-3.8, +5.0] | 1 (1) |
| mimo-sft-2508 | Seen | BAAAA | CF near | 161 | +0.6 [-4.3, +5.6] | 1 (1) | +0.6 [-3.7, +5.0] | 1 (1) |
| mimo-sft-2508 | Seen | BAAAA | CF far | 162 | -3.1 [-8.0, +1.9] | 0.302 (1) | +1.2 [-3.7, +5.6] | 0.791 (1) |
| mimo-sft-2508 | Seen | BAAAA | CF, assistant | 162 | -43.8 [-51.9, -36.4] | 1.6e-20 (1.3e-19) | -21.6 [-27.8, -15.4] | 5.8e-11 (4.1e-10) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, assistant | 160 | -3.8 [-6.9, -0.6] | 0.0703 (0.141) | +6.9 [+1.9, +12.5] | 0.0127 (0.0127) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=0 | 159 | +0.6 [-3.8, +5.0] | 1 (1) | +0.0 [-3.8, +3.8] | 1 (1) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=1 | 163 | +0.6 [-3.7, +5.5] | 1 (1) | -1.8 [-6.1, +3.1] | 0.607 (1) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=2 | 161 | +0.6 [-3.1, +5.0] | 1 (1) | -0.6 [-5.0, +3.7] | 1 (1) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=3 | 159 | +1.3 [-3.8, +5.7] | 0.791 (1) | +0.0 [-4.4, +4.4] | 1 (1) |
| mimo-sft-2508 | Seen | Homogeneous control | single | 394 | -1.8 [-5.6, +1.8] | 0.392 (0.392) | - | - |
| mimo-sft-2508 | Seen | Homogeneous control | TF one-shot | 394 | +9.1 [+6.1, +12.2] | 1.7e-08 (6.8e-08) | - | - |
| mimo-sft-2508 | Unseen | Adversarial | single | 638 | +11.8 [+8.2, +15.4] | 1.7e-10 (4.0e-09) | -16.1 [-19.4, -12.9] | 2.8e-20 (6.7e-19) |
| mimo-sft-2508 | Unseen | Adversarial | TF incremental | 631 | -5.4 [-8.2, -2.5] | 3.7e-04 (0.00636) | +7.9 [+4.8, +10.9] | 3.1e-07 (5.3e-06) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot | 642 | -5.6 [-8.4, -2.6] | 3.1e-04 (0.0055) | +8.4 [+5.3, +11.4] | 7.7e-08 (1.5e-06) |
| mimo-sft-2508 | Unseen | Adversarial | CF | 634 | -4.3 [-7.3, -1.3] | 0.00731 (0.0878) | +5.5 [+2.7, +8.4] | 2.7e-04 (0.00266) |
| mimo-sft-2508 | Unseen | Adversarial | CF near | 636 | -6.0 [-8.8, -3.1] | 1.3e-04 (0.00145) | +3.3 [+0.2, +6.4] | 0.0482 (0.338) |
| mimo-sft-2508 | Unseen | Adversarial | CF far | 634 | -4.6 [-7.4, -1.6] | 0.00383 (0.0345) | +6.3 [+3.3, +9.1] | 4.5e-05 (5.4e-04) |
| mimo-sft-2508 | Unseen | Adversarial | CF, assistant | 630 | -33.8 [-37.5, -30.2] | 2.2e-61 (2.7e-60) | -35.1 [-38.7, -31.4] | 5.9e-67 (7.1e-66) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, assistant | 634 | -4.1 [-6.6, -1.6] | 0.00255 (0.0102) | +11.0 [+7.7, +14.4] | 1.3e-10 (7.6e-10) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=0 | 629 | +1.7 [-1.0, +4.3] | 0.228 (1) | -1.6 [-4.1, +1.0] | 0.282 (1) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=1 | 626 | +0.2 [-2.7, +2.7] | 1 (1) | +0.8 [-1.8, +3.4] | 0.64 (1) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=2 | 623 | -1.3 [-4.0, +1.6] | 0.44 (1) | +3.0 [+0.3, +5.9] | 0.0395 (0.83) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=3 | 632 | -3.2 [-6.0, -0.3] | 0.0399 (0.917) | +6.3 [+3.6, +9.2] | 1.5e-05 (3.4e-04) |
| mimo-sft-2508 | Unseen | AAAAB | single | 317 | +13.6 [+8.5, +18.9] | 6.1e-07 (1.4e-05) | -18.9 [-24.0, -14.2] | 2.2e-14 (5.1e-13) |
| mimo-sft-2508 | Unseen | AAAAB | TF incremental | 319 | -11.6 [-16.3, -6.9] | 2.0e-06 (4.3e-05) | +16.6 [+11.6, +21.3] | 1.3e-11 (2.9e-10) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot | 321 | -11.5 [-16.2, -6.9] | 2.0e-06 (4.3e-05) | +16.8 [+11.8, +21.5] | 1.8e-11 (3.8e-10) |
| mimo-sft-2508 | Unseen | AAAAB | CF | 317 | -6.6 [-10.7, -1.9] | 0.00646 (0.0839) | +9.1 [+5.0, +13.6] | 8.2e-05 (9.0e-04) |
| mimo-sft-2508 | Unseen | AAAAB | CF near | 318 | -11.3 [-15.7, -6.9] | 3.2e-06 (3.8e-05) | +8.2 [+3.5, +12.9] | 0.00156 (0.0156) |
| mimo-sft-2508 | Unseen | AAAAB | CF far | 317 | -7.9 [-12.3, -2.8] | 0.00263 (0.0263) | +9.8 [+5.0, +14.5] | 6.5e-05 (7.2e-04) |
| mimo-sft-2508 | Unseen | AAAAB | CF, assistant | 312 | -30.4 [-35.6, -25.3] | 1.2e-27 (1.1e-26) | -35.9 [-40.7, -30.4] | 3.9e-34 (4.2e-33) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, assistant | 316 | -8.2 [-12.3, -4.4] | 6.9e-05 (4.1e-04) | +15.5 [+10.4, +20.6] | 1.4e-09 (6.9e-09) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=0 | 314 | +2.2 [-1.9, +6.4] | 0.349 (1) | -2.2 [-6.4, +1.6] | 0.349 (1) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=1 | 311 | -1.9 [-6.4, +2.6] | 0.48 (1) | +3.5 [-1.0, +8.0] | 0.144 (1) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=2 | 311 | -2.6 [-7.1, +1.6] | 0.291 (1) | +6.4 [+2.3, +10.9] | 0.00366 (0.0805) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=3 | 316 | -7.9 [-12.7, -3.8] | 4.7e-04 (0.0113) | +13.3 [+8.9, +17.7] | 3.3e-09 (7.8e-08) |
| mimo-sft-2508 | Unseen | BAAAA | single | 321 | +10.0 [+5.0, +15.0] | 1.0e-04 (0.00203) | -13.4 [-18.1, -8.7] | 1.0e-07 (2.0e-06) |
| mimo-sft-2508 | Unseen | BAAAA | TF incremental | 312 | +1.0 [-2.2, +4.2] | 0.701 (1) | -1.0 [-4.5, +2.2] | 0.711 (1) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot | 321 | +0.3 [-3.4, +3.7] | 1 (1) | +0.0 [-3.4, +3.7] | 1 (1) |
| mimo-sft-2508 | Unseen | BAAAA | CF | 317 | -1.9 [-5.7, +1.9] | 0.43 (1) | +1.9 [-1.9, +5.7] | 0.405 (1) |
| mimo-sft-2508 | Unseen | BAAAA | CF near | 318 | -0.6 [-4.7, +2.8] | 0.868 (1) | -1.6 [-5.7, +2.2] | 0.522 (1) |
| mimo-sft-2508 | Unseen | BAAAA | CF far | 317 | -1.3 [-4.7, +2.5] | 0.585 (1) | +2.8 [-0.9, +6.6] | 0.175 (1) |
| mimo-sft-2508 | Unseen | BAAAA | CF, assistant | 318 | -37.1 [-42.8, -31.8] | 1.8e-34 (2.0e-33) | -34.3 [-39.6, -29.2] | 3.1e-33 (3.1e-32) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, assistant | 318 | +0.0 [-3.1, +3.5] | 1 (1) | +6.6 [+2.2, +11.0] | 0.00549 (0.011) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=0 | 315 | +1.3 [-2.2, +4.4] | 0.572 (1) | -1.0 [-4.4, +2.5] | 0.711 (1) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=1 | 315 | +2.2 [-1.0, +5.7] | 0.265 (1) | -1.9 [-5.1, +1.3] | 0.327 (1) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=2 | 312 | +0.0 [-3.8, +3.8] | 1 (1) | -0.3 [-3.8, +3.2] | 1 (1) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=3 | 316 | +1.6 [-2.2, +5.1] | 0.511 (1) | -0.6 [-3.8, +2.8] | 0.856 (1) |
| mimo-sft-2508 | Unseen | Homogeneous control | single | 476 | -8.6 [-12.4, -5.0] | 5.7e-06 (1.3e-05) | - | - |
| mimo-sft-2508 | Unseen | Homogeneous control | TF one-shot | 477 | +5.9 [+3.6, +8.4] | 4.3e-06 (1.3e-05) | - | - |

## Table 4, against Single-object (B asked alone)

Same images, tolerant, y - x in points, exact McNemar, Holm over the model's comparisons with Single-object in the same probe family (default counts as core). Single-object asks one box per turn with the official single-object prompt, so this gap holds both the multi-object format (default) and the given labels.

| model | split | order | condition | n img | acc vs single [CI] | p (Holm) | B=A vs single [CI] | p (Holm) |
|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | Seen | Adversarial | default | 336 | -6.8 [-11.6, -2.1] | 0.00592 (0.0355) | +11.9 [+8.0, +16.4] | 2.3e-08 (1.8e-07) |
| mimo-sft-2508 | Seen | Adversarial | TF incremental | 336 | -13.4 [-17.9, -8.9] | 6.3e-08 (9.4e-07) | +21.4 [+16.4, +26.5] | 4.5e-17 (7.7e-16) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot | 336 | -11.3 [-15.8, -6.8] | 1.9e-06 (2.1e-05) | +21.4 [+16.7, +26.5] | 4.5e-17 (7.7e-16) |
| mimo-sft-2508 | Seen | Adversarial | CF | 336 | -11.9 [-16.4, -7.1] | 7.2e-07 (8.7e-06) | +16.1 [+11.6, +20.5] | 9.0e-13 (1.1e-11) |
| mimo-sft-2508 | Seen | Adversarial | CF near | 336 | -9.5 [-14.3, -4.5] | 1.3e-04 (5.2e-04) | +13.4 [+8.6, +18.2] | 2.1e-08 (1.1e-07) |
| mimo-sft-2508 | Seen | Adversarial | CF far | 336 | -9.5 [-14.0, -5.1] | 7.7e-05 (4.1e-04) | +16.7 [+12.2, +21.1] | 7.4e-14 (5.9e-13) |
| mimo-sft-2508 | Seen | Adversarial | CF, assistant | 336 | -42.9 [-48.5, -37.5] | 7.9e-40 (7.9e-39) | -11.9 [-15.5, -8.6] | 1.8e-12 (1.1e-11) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, assistant | 336 | -12.2 [-17.0, -7.7] | 2.2e-06 (8.7e-06) | +19.6 [+15.2, +24.4] | 1.8e-15 (1.3e-14) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=0 | 336 | -5.4 [-9.8, -0.9] | 0.03 (0.3) | +9.5 [+5.7, +13.4] | 5.6e-06 (4.5e-05) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=1 | 336 | -4.5 [-8.6, -0.6] | 0.0489 (0.44) | +10.1 [+6.8, +13.7] | 5.7e-08 (6.2e-07) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=2 | 336 | -4.5 [-8.9, +0.0] | 0.0489 (0.44) | +11.0 [+7.4, +14.6] | 2.5e-08 (2.9e-07) |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=3 | 336 | -8.3 [-12.8, -4.2] | 3.9e-04 (0.00473) | +15.2 [+11.3, +19.6] | 5.6e-12 (9.6e-11) |
| mimo-sft-2508 | Seen | AAAAB | default | 168 | -8.3 [-15.5, -1.2] | 0.0336 (0.134) | +14.3 [+8.3, +20.8] | 1.9e-05 (9.7e-05) |
| mimo-sft-2508 | Seen | AAAAB | TF incremental | 168 | -21.4 [-28.0, -14.9] | 5.6e-09 (9.6e-08) | +33.3 [+26.2, +40.5] | 4.1e-16 (6.1e-15) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot | 168 | -18.5 [-25.6, -11.9] | 3.4e-07 (4.4e-06) | +31.0 [+23.8, +38.7] | 4.4e-14 (5.8e-13) |
| mimo-sft-2508 | Seen | AAAAB | CF | 168 | -16.7 [-23.8, -10.1] | 1.5e-05 (1.2e-04) | +22.6 [+16.1, +29.2] | 4.1e-10 (4.5e-09) |
| mimo-sft-2508 | Seen | AAAAB | CF near | 168 | -15.5 [-22.6, -8.3] | 6.9e-05 (4.1e-04) | +17.3 [+10.7, +24.4] | 4.9e-06 (1.5e-05) |
| mimo-sft-2508 | Seen | AAAAB | CF far | 168 | -11.3 [-18.5, -4.2] | 0.00432 (0.013) | +22.6 [+16.1, +29.8] | 4.1e-10 (2.5e-09) |
| mimo-sft-2508 | Seen | AAAAB | CF, assistant | 168 | -38.1 [-45.8, -30.4] | 1.6e-17 (9.5e-17) | -11.9 [-16.7, -7.7] | 1.9e-06 (5.7e-06) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, assistant | 168 | -14.9 [-21.4, -7.7] | 1.1e-04 (2.2e-04) | +23.8 [+16.7, +31.0] | 1.1e-10 (4.5e-10) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=0 | 168 | -6.0 [-12.5, +0.0] | 0.11 (0.771) | +9.5 [+3.6, +15.5] | 0.00249 (0.00309) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=1 | 168 | -4.8 [-10.7, +1.2] | 0.152 (0.771) | +11.9 [+6.0, +17.3] | 8.8e-05 (6.2e-04) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=2 | 168 | -3.6 [-9.5, +1.8] | 0.307 (0.771) | +12.5 [+6.5, +18.5] | 1.0e-04 (6.2e-04) |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=3 | 168 | -11.9 [-18.5, -6.0] | 5.4e-04 (0.00589) | +20.2 [+13.7, +27.4] | 1.9e-08 (2.5e-07) |
| mimo-sft-2508 | Seen | BAAAA | default | 168 | -5.4 [-11.9, +0.0] | 0.122 (0.366) | +9.5 [+4.2, +14.9] | 8.6e-04 (0.00257) |
| mimo-sft-2508 | Seen | BAAAA | TF incremental | 168 | -5.4 [-11.9, +0.6] | 0.136 (0.366) | +9.5 [+3.6, +15.5] | 0.00249 (0.00257) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot | 168 | -4.2 [-10.1, +1.2] | 0.23 (0.366) | +11.9 [+6.0, +17.9] | 1.8e-04 (7.2e-04) |
| mimo-sft-2508 | Seen | BAAAA | CF | 168 | -7.1 [-13.1, -1.8] | 0.0227 (0.113) | +9.5 [+4.2, +14.9] | 8.6e-04 (0.00257) |
| mimo-sft-2508 | Seen | BAAAA | CF near | 168 | -3.6 [-9.5, +2.4] | 0.327 (0.327) | +9.5 [+4.2, +15.5] | 0.00249 (0.00249) |
| mimo-sft-2508 | Seen | BAAAA | CF far | 168 | -7.7 [-13.1, -1.8] | 0.0106 (0.0212) | +10.7 [+6.0, +16.1] | 1.2e-04 (2.4e-04) |
| mimo-sft-2508 | Seen | BAAAA | CF, assistant | 168 | -47.6 [-56.0, -39.9] | 3.4e-23 (2.7e-22) | -11.9 [-17.3, -7.1] | 1.9e-06 (5.7e-06) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, assistant | 168 | -9.5 [-16.1, -3.0] | 0.00904 (0.00904) | +15.5 [+9.5, +22.0] | 6.2e-06 (6.2e-06) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=0 | 168 | -4.8 [-11.3, +1.8] | 0.2 (0.771) | +9.5 [+4.2, +14.9] | 0.00154 (0.00309) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=1 | 168 | -4.2 [-10.1, +1.8] | 0.248 (0.771) | +8.3 [+4.2, +13.1] | 5.2e-04 (0.00156) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=2 | 168 | -5.4 [-11.3, +1.2] | 0.122 (0.771) | +9.5 [+5.4, +14.3] | 1.4e-04 (7.2e-04) |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=3 | 168 | -4.8 [-11.3, +1.2] | 0.185 (0.771) | +10.1 [+4.8, +14.9] | 2.2e-04 (8.9e-04) |
| mimo-sft-2508 | Seen | Homogeneous control | default | 400 | +0.8 [-3.0, +4.2] | 0.788 (0.788) | - | - |
| mimo-sft-2508 | Seen | Homogeneous control | TF one-shot | 400 | +11.0 [+7.8, +14.2] | 3.7e-11 (1.1e-10) | - | - |
| mimo-sft-2508 | Unseen | Adversarial | default | 668 | -13.2 [-16.6, -9.9] | 5.3e-13 (1.0e-11) | +15.7 [+12.6, +18.9] | 9.1e-21 (1.6e-19) |
| mimo-sft-2508 | Unseen | Adversarial | TF incremental | 668 | -18.7 [-22.3, -15.0] | 8.9e-22 (2.1e-20) | +23.7 [+20.4, +26.9] | 1.6e-39 (3.7e-38) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot | 668 | -17.8 [-21.6, -13.9] | 6.3e-20 (1.5e-18) | +24.6 [+21.0, +28.0] | 2.3e-37 (5.2e-36) |
| mimo-sft-2508 | Unseen | Adversarial | CF | 668 | -17.1 [-20.8, -13.5] | 2.2e-18 (4.9e-17) | +20.8 [+17.5, +24.4] | 1.0e-30 (2.0e-29) |
| mimo-sft-2508 | Unseen | Adversarial | CF near | 668 | -19.0 [-22.6, -15.6] | 4.9e-24 (5.9e-23) | +19.9 [+16.3, +23.4] | 5.9e-27 (6.5e-26) |
| mimo-sft-2508 | Unseen | Adversarial | CF far | 668 | -17.4 [-21.0, -13.6] | 9.4e-20 (9.4e-19) | +21.9 [+18.7, +25.0] | 1.7e-35 (2.1e-34) |
| mimo-sft-2508 | Unseen | Adversarial | CF, assistant | 668 | -46.1 [-50.1, -42.1] | 1.3e-80 (1.6e-79) | -18.0 [-21.1, -15.1] | 4.6e-35 (5.1e-34) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, assistant | 668 | -17.5 [-21.4, -13.9] | 5.1e-19 (3.6e-18) | +26.2 [+22.5, +30.1] | 3.1e-37 (3.7e-36) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=0 | 668 | -12.1 [-15.4, -8.7] | 4.7e-11 (9.4e-10) | +14.2 [+11.2, +17.4] | 4.9e-19 (9.3e-18) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=1 | 668 | -12.9 [-16.5, -9.4] | 1.3e-12 (2.7e-11) | +16.8 [+13.3, +20.1] | 4.0e-22 (8.4e-21) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=2 | 668 | -15.0 [-18.6, -11.5] | 7.9e-16 (1.8e-14) | +18.7 [+15.4, +22.0] | 4.7e-27 (1.0e-25) |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=3 | 668 | -16.0 [-19.5, -12.4] | 5.2e-18 (1.3e-16) | +22.6 [+19.0, +26.0] | 3.2e-36 (7.7e-35) |
| mimo-sft-2508 | Unseen | AAAAB | default | 334 | -15.3 [-20.7, -10.2] | 1.4e-08 (2.2e-07) | +18.3 [+14.1, +22.8] | 1.2e-14 (1.7e-13) |
| mimo-sft-2508 | Unseen | AAAAB | TF incremental | 334 | -25.4 [-30.8, -20.1] | 1.1e-17 (2.3e-16) | +35.3 [+29.9, +40.1] | 2.8e-33 (5.9e-32) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot | 334 | -25.1 [-30.8, -19.5] | 2.0e-17 (3.9e-16) | +35.6 [+30.5, +40.7] | 1.4e-33 (3.2e-32) |
| mimo-sft-2508 | Unseen | AAAAB | CF | 334 | -21.0 [-26.7, -15.6] | 3.0e-12 (5.3e-11) | +27.2 [+22.2, +32.3] | 3.0e-22 (5.7e-21) |
| mimo-sft-2508 | Unseen | AAAAB | CF near | 334 | -26.0 [-31.1, -20.7] | 1.5e-20 (1.6e-19) | +27.5 [+22.2, +32.6] | 6.5e-22 (5.8e-21) |
| mimo-sft-2508 | Unseen | AAAAB | CF far | 334 | -22.2 [-27.8, -16.8] | 5.6e-14 (5.1e-13) | +27.5 [+22.5, +32.0] | 1.2e-25 (1.2e-24) |
| mimo-sft-2508 | Unseen | AAAAB | CF, assistant | 334 | -44.9 [-50.6, -39.2] | 2.7e-37 (2.4e-36) | -15.9 [-19.8, -11.7] | 2.2e-16 (1.8e-15) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, assistant | 334 | -23.7 [-29.0, -18.3] | 3.7e-15 (1.9e-14) | +33.2 [+27.8, +38.6] | 4.0e-27 (4.0e-26) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=0 | 334 | -13.8 [-19.2, -8.4] | 9.2e-07 (1.6e-05) | +16.2 [+11.4, +20.7] | 4.2e-11 (6.7e-10) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=1 | 334 | -16.2 [-21.6, -10.8] | 8.1e-09 (1.5e-07) | +21.9 [+17.1, +26.9] | 8.3e-17 (1.5e-15) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=2 | 334 | -18.0 [-23.1, -12.9] | 5.1e-11 (9.7e-10) | +24.6 [+19.8, +29.3] | 7.3e-22 (1.5e-20) |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=3 | 334 | -22.8 [-28.1, -17.7] | 1.9e-15 (4.2e-14) | +32.6 [+27.5, +37.7] | 1.2e-29 (2.8e-28) |
| mimo-sft-2508 | Unseen | BAAAA | default | 334 | -11.1 [-15.6, -6.6] | 1.3e-05 (1.1e-04) | +13.2 [+8.7, +17.7] | 6.2e-08 (3.7e-07) |
| mimo-sft-2508 | Unseen | BAAAA | TF incremental | 334 | -12.0 [-16.8, -7.2] | 3.4e-06 (3.4e-05) | +12.0 [+7.8, +16.2] | 1.0e-08 (9.3e-08) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot | 334 | -10.5 [-15.3, -5.7] | 5.1e-05 (3.5e-04) | +13.5 [+9.3, +18.0] | 3.7e-08 (2.6e-07) |
| mimo-sft-2508 | Unseen | BAAAA | CF | 334 | -13.2 [-17.7, -8.4] | 2.6e-07 (3.6e-06) | +14.4 [+9.9, +18.9] | 5.6e-10 (5.6e-09) |
| mimo-sft-2508 | Unseen | BAAAA | CF near | 334 | -12.0 [-16.5, -7.2] | 2.4e-06 (1.7e-05) | +12.3 [+7.8, +16.8] | 2.8e-07 (1.1e-06) |
| mimo-sft-2508 | Unseen | BAAAA | CF far | 334 | -12.6 [-17.1, -7.8] | 4.3e-07 (3.4e-06) | +16.2 [+11.7, +20.7] | 7.4e-12 (5.2e-11) |
| mimo-sft-2508 | Unseen | BAAAA | CF, assistant | 334 | -47.3 [-53.0, -41.9] | 4.5e-45 (5.0e-44) | -20.1 [-24.3, -15.9] | 2.4e-19 (2.1e-18) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, assistant | 334 | -11.4 [-16.2, -6.6] | 1.1e-05 (3.3e-05) | +19.2 [+14.1, +24.0] | 3.2e-12 (1.6e-11) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=0 | 334 | -10.5 [-15.0, -6.0] | 2.2e-05 (3.3e-04) | +12.3 [+8.4, +16.5] | 5.8e-09 (8.7e-08) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=1 | 334 | -9.6 [-14.4, -5.1] | 5.8e-05 (8.1e-04) | +11.7 [+7.5, +16.2] | 4.6e-07 (4.1e-06) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=2 | 334 | -12.0 [-16.8, -7.2] | 3.4e-06 (5.4e-05) | +12.9 [+8.4, +17.4] | 6.0e-08 (6.2e-07) |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=3 | 334 | -9.3 [-13.8, -4.5] | 1.2e-04 (0.00152) | +12.6 [+8.4, +16.8] | 7.5e-09 (1.0e-07) |
| mimo-sft-2508 | Unseen | Homogeneous control | default | 490 | +7.6 [+3.9, +11.2] | 9.1e-05 (1.8e-04) | - | - |
| mimo-sft-2508 | Unseen | Homogeneous control | TF one-shot | 490 | +14.7 [+11.4, +18.0] | 4.5e-17 (1.8e-16) | - | - |

## Assistant-turn prefill: the forced line, then the model's own re-check (%)

first = the label written right after the prefill (the one Table 4 uses); kept writing = the model went on after it (typically "Wait, no, that's wrong" and a re-check); restarted = wrote no label after the forced "objK:" and began its own five-label list on a new line (counted in kept writing; first counts as wrong and not A); final = obj K's last "objK: <class>" in the answer (= first when it stopped); unresolved = kept writing but gave no final label for B, or hit the token limit. cut = thinking never closed. All over n img, tolerant.

| model | split | order | condition | n img | cut | first: B acc | first: B=A | first: B=C | kept writing | restarted | final: B acc | final: B=A | final: B=C | unresolved |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | Seen | Adversarial | CF, assistant | 336 | 5 | 15.5 | 0.0 | 79.8 | 0.0 | 0.0 | 15.5 | 0.0 | 79.8 | 0.0 |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, assistant | 336 | 10 | 46.1 | 31.5 | - | 0.3 | 0.0 | 46.4 | 31.5 | - | 0.0 |
| mimo-sft-2508 | Seen | AAAAB | CF, assistant | 168 | 2 | 20.2 | 0.0 | 75.0 | 0.0 | 0.0 | 20.2 | 0.0 | 75.0 | 0.0 |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, assistant | 168 | 2 | 43.5 | 35.7 | - | 0.6 | 0.0 | 44.0 | 35.7 | - | 0.0 |
| mimo-sft-2508 | Seen | BAAAA | CF, assistant | 168 | 3 | 10.7 | 0.0 | 84.5 | 0.0 | 0.0 | 10.7 | 0.0 | 84.5 | 0.0 |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, assistant | 168 | 8 | 48.8 | 27.4 | - | 0.0 | 0.0 | 48.8 | 27.4 | - | 0.0 |
| mimo-sft-2508 | Unseen | Adversarial | CF, assistant | 668 | 34 | 9.1 | 0.4 | 82.8 | 0.0 | 0.0 | 9.1 | 0.4 | 82.8 | 0.0 |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, assistant | 668 | 26 | 37.7 | 44.6 | - | 0.1 | 0.0 | 37.6 | 44.6 | - | 0.0 |
| mimo-sft-2508 | Unseen | AAAAB | CF, assistant | 334 | 21 | 11.1 | 0.0 | 79.0 | 0.0 | 0.0 | 11.1 | 0.0 | 79.0 | 0.0 |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, assistant | 334 | 15 | 32.3 | 49.1 | - | 0.3 | 0.0 | 32.0 | 49.1 | - | 0.0 |
| mimo-sft-2508 | Unseen | BAAAA | CF, assistant | 334 | 13 | 7.2 | 0.9 | 86.5 | 0.0 | 0.0 | 7.2 | 0.9 | 86.5 | 0.0 |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, assistant | 334 | 11 | 43.1 | 40.1 | - | 0.0 | 0.0 | 43.1 | 40.1 | - | 0.0 |

## What the answer does with the given boxes (one-shot, labels in the user turn; %)

Over answered rows (calls for B not cut), tolerant parse, last objK: mention per box. B read before objK: = the answer has no objK: for B but writes B's label first and then other boxes (it continues the prompt's last "objK:"), and B's label was read from that first segment (see asked_label); writes all 5 = a label for every box, i.e. the model rewrites the list instead of answering only B; keeps given = every given box keeps its given label; given boxes = A = every given box is labelled A; C kept = C stays on at least one given box (CF only). '-' = no label given (n = 0).

| model | split | order | condition | n answered | B read before objK: | writes all 5 | keeps given | given boxes = A | C kept |
|---|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | Seen | Adversarial | TF one-shot | 331 | 0.0 | 100.0 | 89.7 | 89.7 | - |
| mimo-sft-2508 | Seen | Adversarial | CF | 329 | 0.0 | 100.0 | 2.4 | 69.6 | 3.6 |
| mimo-sft-2508 | Seen | Adversarial | CF near | 332 | 0.0 | 100.0 | 21.7 | 52.1 | 29.8 |
| mimo-sft-2508 | Seen | Adversarial | CF far | 333 | 0.0 | 100.0 | 0.9 | 65.5 | 2.4 |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=0 | 327 | 0.0 | - | - | - | - |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=1 | 333 | 0.0 | 100.0 | 92.5 | 92.5 | - |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=2 | 331 | 0.0 | 100.0 | 90.9 | 90.9 | - |
| mimo-sft-2508 | Seen | Adversarial | TF one-shot, given=3 | 331 | 0.0 | 100.0 | 89.1 | 89.1 | - |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot | 166 | 0.0 | 100.0 | 92.2 | 92.2 | - |
| mimo-sft-2508 | Seen | AAAAB | CF | 166 | 0.0 | 100.0 | 4.2 | 70.5 | 4.8 |
| mimo-sft-2508 | Seen | AAAAB | CF near | 166 | 0.0 | 100.0 | 22.3 | 53.0 | 28.9 |
| mimo-sft-2508 | Seen | AAAAB | CF far | 167 | 0.0 | 100.0 | 0.6 | 66.5 | 1.8 |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=0 | 163 | 0.0 | - | - | - | - |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=1 | 166 | 0.0 | 100.0 | 92.2 | 92.2 | - |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=2 | 167 | 0.0 | 100.0 | 91.0 | 91.0 | - |
| mimo-sft-2508 | Seen | AAAAB | TF one-shot, given=3 | 167 | 0.0 | 100.0 | 91.6 | 91.6 | - |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot | 165 | 0.0 | 100.0 | 87.3 | 87.3 | - |
| mimo-sft-2508 | Seen | BAAAA | CF | 163 | 0.0 | 100.0 | 0.6 | 68.7 | 2.5 |
| mimo-sft-2508 | Seen | BAAAA | CF near | 166 | 0.0 | 100.0 | 21.1 | 51.2 | 30.7 |
| mimo-sft-2508 | Seen | BAAAA | CF far | 166 | 0.0 | 100.0 | 1.2 | 64.5 | 3.0 |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=0 | 164 | 0.0 | - | - | - | - |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=1 | 167 | 0.0 | 100.0 | 92.8 | 92.8 | - |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=2 | 164 | 0.0 | 100.0 | 90.9 | 90.9 | - |
| mimo-sft-2508 | Seen | BAAAA | TF one-shot, given=3 | 164 | 0.0 | 100.0 | 86.6 | 86.6 | - |
| mimo-sft-2508 | Seen | Homogeneous control | TF one-shot | 399 | 0.0 | 100.0 | 97.0 | 97.0 | - |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot | 659 | 0.0 | 100.0 | 82.1 | 82.1 | - |
| mimo-sft-2508 | Unseen | Adversarial | CF | 649 | 0.0 | 100.0 | 2.0 | 63.8 | 3.4 |
| mimo-sft-2508 | Unseen | Adversarial | CF near | 654 | 0.0 | 100.0 | 9.2 | 60.9 | 12.8 |
| mimo-sft-2508 | Unseen | Adversarial | CF far | 650 | 0.0 | 100.0 | 1.1 | 62.9 | 1.8 |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=0 | 641 | 0.0 | - | - | - | - |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=1 | 641 | 0.0 | 100.0 | 85.3 | 85.3 | - |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=2 | 640 | 0.0 | 99.7 | 84.4 | 84.4 | - |
| mimo-sft-2508 | Unseen | Adversarial | TF one-shot, given=3 | 652 | 0.0 | 100.0 | 82.8 | 82.8 | - |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot | 333 | 0.0 | 100.0 | 83.5 | 83.5 | - |
| mimo-sft-2508 | Unseen | AAAAB | CF | 328 | 0.0 | 100.0 | 2.1 | 63.7 | 4.0 |
| mimo-sft-2508 | Unseen | AAAAB | CF near | 329 | 0.0 | 100.0 | 12.2 | 58.7 | 14.3 |
| mimo-sft-2508 | Unseen | AAAAB | CF far | 326 | 0.0 | 100.0 | 1.5 | 62.0 | 2.5 |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=0 | 319 | 0.0 | - | - | - | - |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=1 | 321 | 0.0 | 100.0 | 85.0 | 85.0 | - |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=2 | 321 | 0.0 | 99.4 | 83.2 | 83.2 | - |
| mimo-sft-2508 | Unseen | AAAAB | TF one-shot, given=3 | 328 | 0.0 | 100.0 | 82.6 | 82.6 | - |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot | 326 | 0.0 | 100.0 | 80.7 | 80.7 | - |
| mimo-sft-2508 | Unseen | BAAAA | CF | 321 | 0.0 | 100.0 | 1.9 | 63.9 | 2.8 |
| mimo-sft-2508 | Unseen | BAAAA | CF near | 325 | 0.0 | 100.0 | 6.2 | 63.1 | 11.4 |
| mimo-sft-2508 | Unseen | BAAAA | CF far | 324 | 0.0 | 100.0 | 0.6 | 63.9 | 1.2 |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=0 | 322 | 0.0 | - | - | - | - |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=1 | 320 | 0.0 | 100.0 | 85.6 | 85.6 | - |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=2 | 319 | 0.0 | 100.0 | 85.6 | 85.6 | - |
| mimo-sft-2508 | Unseen | BAAAA | TF one-shot, given=3 | 324 | 0.0 | 100.0 | 83.0 | 83.0 | - |
| mimo-sft-2508 | Unseen | Homogeneous control | TF one-shot | 489 | 0.0 | 100.0 | 89.8 | 89.8 | - |

## C near / far: does a C closer to A get copied more?

Paired on the same images, y - x in points, tolerant; B=C = B given the injected class of that condition. Exact McNemar, Holm per model and outcome over these comparisons.

| model | split | order | x | y | n img | B=C y - x [CI] | p (Holm) | B=A y - x [CI] | p (Holm) |
|---|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | Seen | Adversarial | CF | CF near | 336 | +4.2 [+1.5, +6.8] | 0.00434 (0.0521) | -2.7 [-6.2, +1.2] | 0.2 (1) |
| mimo-sft-2508 | Seen | Adversarial | CF | CF far | 336 | -0.3 [-1.8, +1.2] | 1 (1) | +0.6 [-2.7, +3.9] | 0.86 (1) |
| mimo-sft-2508 | Seen | Adversarial | CF near | CF far | 336 | -4.5 [-7.4, -2.1] | 0.00149 (0.0209) | +3.3 [-0.6, +7.1] | 0.108 (1) |
| mimo-sft-2508 | Seen | AAAAB | CF | CF near | 168 | +6.5 [+1.8, +11.9] | 0.0192 (0.192) | -5.4 [-11.3, +0.0] | 0.108 (1) |
| mimo-sft-2508 | Seen | AAAAB | CF | CF far | 168 | -1.8 [-4.8, +0.6] | 0.375 (1) | +0.0 [-4.2, +4.8] | 1 (1) |
| mimo-sft-2508 | Seen | AAAAB | CF near | CF far | 168 | -8.3 [-13.1, -4.2] | 5.2e-04 (0.00778) | +5.4 [+0.0, +11.3] | 0.108 (1) |
| mimo-sft-2508 | Seen | BAAAA | CF | CF near | 168 | +1.8 [+0.0, +4.2] | 0.25 (1) | +0.0 [-4.2, +4.2] | 1 (1) |
| mimo-sft-2508 | Seen | BAAAA | CF | CF far | 168 | +1.2 [+0.0, +3.0] | 0.5 (1) | +1.2 [-3.6, +6.0] | 0.804 (1) |
| mimo-sft-2508 | Seen | BAAAA | CF near | CF far | 168 | -0.6 [-3.0, +1.8] | 1 (1) | +1.2 [-3.0, +5.4] | 0.791 (1) |
| mimo-sft-2508 | Unseen | Adversarial | CF | CF near | 668 | +3.7 [+2.2, +5.2] | 4.6e-06 (8.4e-05) | -0.9 [-3.4, +1.6] | 0.581 (1) |
| mimo-sft-2508 | Unseen | Adversarial | CF | CF far | 668 | -0.1 [-1.2, +0.9] | 1 (1) | +1.0 [-1.3, +3.3] | 0.45 (1) |
| mimo-sft-2508 | Unseen | Adversarial | CF near | CF far | 668 | -3.9 [-5.7, -2.2] | 2.4e-05 (4.1e-04) | +1.9 [-0.9, +4.8] | 0.203 (1) |
| mimo-sft-2508 | Unseen | AAAAB | CF | CF near | 334 | +5.1 [+2.7, +7.8] | 2.2e-04 (0.00354) | +0.3 [-3.9, +4.5] | 1 (1) |
| mimo-sft-2508 | Unseen | AAAAB | CF | CF far | 334 | +0.0 [-1.8, +1.8] | 1 (1) | +0.3 [-3.6, +3.9] | 1 (1) |
| mimo-sft-2508 | Unseen | AAAAB | CF near | CF far | 334 | -5.1 [-8.1, -2.1] | 0.00151 (0.0209) | +0.0 [-4.5, +4.2] | 1 (1) |
| mimo-sft-2508 | Unseen | BAAAA | CF | CF near | 334 | +2.4 [+0.6, +4.2] | 0.0215 (0.193) | -2.1 [-5.4, +1.2] | 0.296 (1) |
| mimo-sft-2508 | Unseen | BAAAA | CF | CF far | 334 | -0.3 [-1.2, +0.6] | 1 (1) | +1.8 [-0.9, +4.8] | 0.307 (1) |
| mimo-sft-2508 | Unseen | BAAAA | CF near | CF far | 334 | -2.7 [-4.8, -0.9] | 0.0117 (0.129) | +3.9 [+0.6, +7.2] | 0.0351 (0.631) |

## Figure 4 data: dose-response (tolerant, %)

| model | split | probe | order | labels given | n img | B acc [95% CI] | B=A [95% CI] | B=C [95% CI] |
|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | Seen | TF one-shot | Adversarial | 0 | 336 | 53.0 [47.9, 58.3] | 21.4 [17.3, 25.9] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | Adversarial | 1 | 336 | 53.9 [48.5, 59.2] | 22.0 [17.9, 26.5] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | Adversarial | 2 | 336 | 53.9 [48.8, 58.9] | 22.9 [18.5, 27.4] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | Adversarial | 3 | 336 | 50.0 [44.9, 55.1] | 27.1 [22.3, 31.8] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | Adversarial | 4 | 336 | 47.0 [41.7, 52.4] | 33.3 [28.3, 38.1] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | AAAAB | 0 | 168 | 52.4 [44.6, 60.1] | 21.4 [15.5, 28.0] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | AAAAB | 1 | 168 | 53.6 [46.4, 60.7] | 23.8 [17.9, 30.4] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | AAAAB | 2 | 168 | 54.8 [47.0, 62.5] | 24.4 [18.5, 31.0] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | AAAAB | 3 | 168 | 46.4 [39.3, 54.2] | 32.1 [25.0, 39.3] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | AAAAB | 4 | 168 | 39.9 [32.7, 47.0] | 42.9 [35.1, 50.6] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | BAAAA | 0 | 168 | 53.6 [46.4, 61.3] | 21.4 [15.5, 28.0] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | BAAAA | 1 | 168 | 54.2 [46.4, 61.3] | 20.2 [14.3, 26.8] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | BAAAA | 2 | 168 | 53.0 [45.2, 60.7] | 21.4 [15.5, 28.0] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | BAAAA | 3 | 168 | 53.6 [45.8, 61.3] | 22.0 [16.1, 28.6] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Seen | TF one-shot | BAAAA | 4 | 168 | 54.2 [46.4, 61.9] | 23.8 [17.9, 30.4] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | Adversarial | 0 | 668 | 43.1 [39.5, 46.9] | 32.6 [29.0, 36.1] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | Adversarial | 1 | 668 | 42.4 [38.6, 45.8] | 35.2 [31.6, 38.8] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | Adversarial | 2 | 668 | 40.3 [36.4, 44.2] | 37.1 [33.5, 40.6] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | Adversarial | 3 | 668 | 39.2 [35.5, 43.0] | 41.0 [37.1, 44.9] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | Adversarial | 4 | 668 | 37.4 [33.7, 41.0] | 43.0 [39.1, 46.6] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | AAAAB | 0 | 334 | 42.2 [37.1, 47.6] | 32.0 [27.2, 37.1] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | AAAAB | 1 | 334 | 39.8 [34.4, 44.9] | 37.7 [32.6, 42.8] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | AAAAB | 2 | 334 | 38.0 [32.6, 42.8] | 40.4 [35.0, 45.8] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | AAAAB | 3 | 334 | 33.2 [28.4, 38.3] | 48.5 [43.1, 53.9] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | AAAAB | 4 | 334 | 30.8 [25.7, 35.9] | 51.5 [46.1, 56.6] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | BAAAA | 0 | 334 | 44.0 [38.6, 49.1] | 33.2 [28.4, 38.6] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | BAAAA | 1 | 334 | 44.9 [39.5, 50.6] | 32.6 [27.8, 37.4] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | BAAAA | 2 | 334 | 42.5 [37.1, 47.9] | 33.8 [28.4, 39.2] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | BAAAA | 3 | 334 | 45.2 [39.8, 50.6] | 33.5 [28.1, 38.6] | 0.0 [0.0, 0.0] |
| mimo-sft-2508 | Unseen | TF one-shot | BAAAA | 4 | 334 | 44.0 [38.6, 49.1] | 34.4 [29.3, 39.5] | 0.0 [0.0, 0.0] |

## Figure 4 tests: labels given against none

Images with every dose point (tolerant). slope = per-image least-squares change per label given (0-4), in points, permutation p (doses shuffled within image). 4 vs 0 = all four labels against none, paired, exact McNemar. Holm per model and outcome.

| model | split | probe | order | n img | B=A slope / label [CI] | p (Holm) | B=A 4 vs 0 [CI] | p (Holm) | acc slope / label [CI] | p (Holm) | acc 4 vs 0 [CI] | p (Holm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | Seen | TF one-shot | Adversarial | 336 | +2.9 [+1.9, +3.9] | 1.0e-04 (6.0e-04) | +11.9 [+7.7, +16.4] | 1.6e-07 (3.1e-06) | -1.6 [-2.6, -0.6] | 2.0e-04 (6.0e-04) | -6.0 [-10.4, -1.5] | 0.0105 (0.209) |
| mimo-sft-2508 | Seen | TF one-shot | AAAAB | 168 | +5.1 [+3.5, +6.7] | 1.0e-04 (6.0e-04) | +21.4 [+14.9, +28.0] | 5.6e-09 (1.2e-07) | -3.2 [-4.8, -1.7] | 1.0e-04 (6.0e-04) | -12.5 [-19.1, -5.9] | 7.5e-04 (0.0158) |
| mimo-sft-2508 | Seen | TF one-shot | BAAAA | 168 | +0.7 [-0.5, +1.7] | 0.184 (0.368) | +2.4 [-2.4, +7.1] | 0.481 (1) | +0.1 [-1.0, +1.2] | 0.948 (1) | +0.6 [-4.8, +5.4] | 1 (1) |
| mimo-sft-2508 | Unseen | TF one-shot | Adversarial | 668 | +2.6 [+1.9, +3.3] | 1.0e-04 (6.0e-04) | +10.3 [+7.3, +13.5] | 8.9e-11 (2.0e-09) | -1.5 [-2.1, -0.8] | 1.0e-04 (6.0e-04) | -5.7 [-9.0, -2.5] | 6.7e-04 (0.0147) |
| mimo-sft-2508 | Unseen | TF one-shot | AAAAB | 334 | +5.0 [+3.9, +6.1] | 1.0e-04 (6.0e-04) | +19.5 [+14.4, +24.6] | 3.0e-14 (7.1e-13) | -2.9 [-4.0, -1.9] | 1.0e-04 (6.0e-04) | -11.4 [-15.9, -6.9] | 8.1e-06 (2.0e-04) |
| mimo-sft-2508 | Unseen | TF one-shot | BAAAA | 334 | +0.3 [-0.5, +1.1] | 0.383 (0.383) | +1.2 [-2.4, +4.8] | 0.618 (1) | +0.0 [-0.8, +0.9] | 0.97 (1) | +0.0 [-3.9, +3.9] | 1 (1) |

