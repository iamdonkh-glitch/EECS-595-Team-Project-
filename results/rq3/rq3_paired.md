# RQ3 paired tests: error categories between conditions on the same objects

Files (32): rq1_mimo-rl-2508_adversarial_default_train.jsonl, rq1_mimo-rl-2508_adversarial_default_validation.jsonl, rq1_mimo-rl-2508_adversarial_single_train.jsonl, rq1_mimo-rl-2508_adversarial_single_validation.jsonl, rq1_mimo-rl-2508_default_train.jsonl, rq1_mimo-rl-2508_default_validation.jsonl, rq1_mimo-rl-2508_single_train.jsonl, rq1_mimo-rl-2508_single_validation.jsonl, rq1_mimo-sft-2508_adversarial_default_train.jsonl, rq1_mimo-sft-2508_adversarial_default_validation.jsonl, rq1_mimo-sft-2508_adversarial_single_train.jsonl, rq1_mimo-sft-2508_adversarial_single_validation.jsonl, rq1_mimo-sft-2508_default_train.jsonl, rq1_mimo-sft-2508_default_validation.jsonl, rq1_mimo-sft-2508_single_train.jsonl, rq1_mimo-sft-2508_single_validation.jsonl, rq1_qwen3vl-8b-instruct_adversarial_default_train.jsonl, rq1_qwen3vl-8b-instruct_adversarial_default_validation.jsonl, rq1_qwen3vl-8b-instruct_adversarial_single_train.jsonl, rq1_qwen3vl-8b-instruct_adversarial_single_validation.jsonl, rq1_qwen3vl-8b-instruct_default_train.jsonl, rq1_qwen3vl-8b-instruct_default_validation.jsonl, rq1_qwen3vl-8b-instruct_single_train.jsonl, rq1_qwen3vl-8b-instruct_single_validation.jsonl, rq1_qwen3vl-8b-thinking_adversarial_default_train.jsonl, rq1_qwen3vl-8b-thinking_adversarial_default_validation.jsonl, rq1_qwen3vl-8b-thinking_adversarial_single_train.jsonl, rq1_qwen3vl-8b-thinking_adversarial_single_validation.jsonl, rq1_qwen3vl-8b-thinking_default_train.jsonl, rq1_qwen3vl-8b-thinking_default_validation.jsonl, rq1_qwen3vl-8b-thinking_single_train.jsonl, rq1_qwen3vl-8b-thinking_single_validation.jsonl

Categories as in `rq3_table3.py` (tolerant parse primary). Rates are % of the matched objects (all five subsets pooled) or, for B=A, % of B boxes. diff = y - x in points; CI = paired bootstrap over images; McNemar = exact, on discordant objects; Holm inside each table and parser. 'uncut' = tolerant diff on objects that neither condition's call cut (no CI or test).

## (a) Reasoning version vs non-reasoning version, per probe (x = non-reasoning)

| comparison | probe | split | category | n | tolerant x -> y (%) | diff [95% CI] | b / c | p | Holm p | strict diff (Holm p) | tolerant diff, uncut (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 -> mimo-rl-2508 | default | Seen | truncated | 12935 | 5.6 -> 11.2 | +5.6 [+4.4, +6.9] | 380 / 1105 | 4.1e-82 | 1.5e-80 | +5.6 (1.3e-80) | - |
| mimo-sft-2508 -> mimo-rl-2508 | default | Seen | borrowed | 12935 | 11.3 -> 9.0 | -2.3 [-2.9, -1.6] | 721 / 428 | 4.7e-18 | 1.4e-16 | -2.8 (1.5e-24) | -1.1 (11100) |
| mimo-sft-2508 -> mimo-rl-2508 | default | Seen | in-image | 12935 | 8.9 -> 6.9 | -2.0 [-2.5, -1.5] | 509 / 254 | 1.6e-20 | 5.3e-19 | -2.4 (2.8e-28) | -1.4 (11100) |
| mimo-sft-2508 -> mimo-rl-2508 | default | Seen | invented | 12935 | 8.7 -> 7.8 | -0.9 [-1.5, -0.3] | 515 / 398 | 0.00012 | 0.002 | -1.7 (9.4e-12) | -0.4 (11100) |
| mimo-sft-2508 -> mimo-rl-2508 | default | Seen | off-list | 12935 | 0.2 -> 0.0 | -0.2 [-0.4, -0.1] | 32 / 2 | 6.9e-08 | 1.3e-06 | +0.7 (9.5e-13) | -0.2 (11100) |
| mimo-sft-2508 -> mimo-rl-2508 | default | Unseen | truncated | 12880 | 6.2 -> 13.5 | +7.3 [+5.9, +8.6] | 410 / 1345 | 6.9e-116 | 2.6e-114 | +7.3 (2.4e-114) | - |
| mimo-sft-2508 -> mimo-rl-2508 | default | Unseen | borrowed | 12880 | 11.7 -> 9.1 | -2.6 [-3.2, -1.9] | 724 / 391 | 1.3e-23 | 4.2e-22 | -3.8 (4.2e-47) | -1.6 (10735) |
| mimo-sft-2508 -> mimo-rl-2508 | default | Unseen | in-image | 12880 | 11.5 -> 9.4 | -2.1 [-2.8, -1.5] | 600 / 326 | 1.6e-19 | 5e-18 | -3.2 (3.5e-40) | -1.0 (10735) |
| mimo-sft-2508 -> mimo-rl-2508 | default | Unseen | invented | 12880 | 7.5 -> 6.0 | -1.5 [-2.1, -0.9] | 510 / 319 | 3.4e-11 | 8.5e-10 | -2.5 (3.8e-28) | -0.6 (10735) |
| mimo-sft-2508 -> mimo-rl-2508 | default | Unseen | off-list | 12880 | 0.1 -> 0.0 | -0.1 [-0.2, +0.0] | 17 / 3 | 0.003 | 0.033 | +1.2 (2.5e-32) | -0.1 (10735) |
| mimo-sft-2508 -> mimo-rl-2508 | single | Seen | truncated | 12935 | 1.1 -> 1.0 | -0.1 [-0.4, +0.1] | 107 / 90 | 0.254 | 1.000 | -0.1 (0.682) | - |
| mimo-sft-2508 -> mimo-rl-2508 | single | Seen | borrowed | 12935 | 9.4 -> 9.5 | +0.1 [-0.4, +0.6] | 404 / 416 | 0.701 | 1.000 | -3.3 (5.5e-45) | +0.1 (12699) |
| mimo-sft-2508 -> mimo-rl-2508 | single | Seen | in-image | 12935 | 9.2 -> 7.8 | -1.5 [-1.9, -1.0] | 452 / 264 | 2.1e-12 | 5.4e-11 | -4.6 (3.7e-102) | -1.5 (12699) |
| mimo-sft-2508 -> mimo-rl-2508 | single | Seen | invented | 12935 | 9.0 -> 8.7 | -0.3 [-0.8, +0.2] | 468 / 428 | 0.193 | 1.000 | -4.4 (2.2e-78) | -0.3 (12699) |
| mimo-sft-2508 -> mimo-rl-2508 | single | Seen | off-list | 12935 | 0.4 -> 0.0 | -0.4 [-0.6, -0.3] | 55 / 0 | 5.6e-17 | 1.6e-15 | +26.7 (0) | -0.3 (12699) |
| mimo-sft-2508 -> mimo-rl-2508 | single | Unseen | truncated | 12880 | 1.0 -> 1.2 | +0.2 [-0.0, +0.4] | 87 / 111 | 0.102 | 0.917 | +0.2 (0.668) | - |
| mimo-sft-2508 -> mimo-rl-2508 | single | Unseen | borrowed | 12880 | 10.8 -> 10.5 | -0.3 [-0.8, +0.3] | 460 / 425 | 0.253 | 1.000 | -4.8 (1.2e-85) | -0.3 (12635) |
| mimo-sft-2508 -> mimo-rl-2508 | single | Unseen | in-image | 12880 | 13.3 -> 11.8 | -1.5 [-2.1, -0.9] | 549 / 357 | 1.9e-10 | 4.6e-09 | -6.9 (3.3e-159) | -1.5 (12635) |
| mimo-sft-2508 -> mimo-rl-2508 | single | Unseen | invented | 12880 | 9.1 -> 7.9 | -1.2 [-1.8, -0.6] | 529 / 369 | 1e-07 | 1.8e-06 | -5.3 (1.1e-113) | -1.1 (12635) |
| mimo-sft-2508 -> mimo-rl-2508 | single | Unseen | off-list | 12880 | 0.3 -> 0.0 | -0.3 [-0.4, -0.2] | 39 / 3 | 5.6e-09 | 1.2e-07 | +31.3 (0) | -0.2 (12635) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | Seen | truncated | 12935 | 0.0 -> 12.1 | +12.1 [+10.7, +13.5] | 0 / 1565 | 0 | 0 | +12.1 (0) | - |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | Seen | borrowed | 12935 | 8.8 -> 8.5 | -0.3 [-0.8, +0.2] | 455 / 412 | 0.154 | 1.000 | -0.3 (0.682) | +1.3 (11370) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | Seen | in-image | 12935 | 6.8 -> 7.0 | +0.2 [-0.3, +0.8] | 327 / 356 | 0.284 | 1.000 | +0.2 (0.682) | +1.5 (11370) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | Seen | invented | 12935 | 5.0 -> 5.2 | +0.3 [-0.3, +0.9] | 323 / 361 | 0.157 | 1.000 | +0.3 (0.682) | +1.1 (11370) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | Seen | off-list | 12935 | 0.8 -> 0.1 | -0.8 [-1.0, -0.6] | 104 / 6 | 3.5e-24 | 1.2e-22 | -0.8 (5.4e-24) | -0.4 (11370) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | Unseen | truncated | 12880 | 0.2 -> 13.9 | +13.8 [+12.3, +15.4] | 15 / 1790 | 0 | 0 | +13.8 (0) | - |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | Unseen | borrowed | 12880 | 10.3 -> 9.5 | -0.8 [-1.4, -0.2] | 515 / 415 | 0.001 | 0.016 | -0.7 (0.020) | +1.2 (11070) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | Unseen | in-image | 12880 | 10.5 -> 9.9 | -0.6 [-1.3, +0.2] | 466 / 395 | 0.017 | 0.170 | -0.4 (0.668) | +1.8 (11070) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | Unseen | invented | 12880 | 4.4 -> 4.7 | +0.2 [-0.3, +0.7] | 255 / 286 | 0.197 | 1.000 | +0.3 (0.682) | +1.2 (11070) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | default | Unseen | off-list | 12880 | 0.6 -> 0.0 | -0.6 [-0.8, -0.4] | 82 / 5 | 5.1e-19 | 1.5e-17 | -0.6 (2.7e-18) | -0.3 (11070) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | Seen | truncated | 12935 | 0.0 -> 1.4 | +1.4 [+1.2, +1.6] | 0 / 178 | 5.2e-54 | 1.9e-52 | +1.4 (1.5e-52) | - |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | Seen | borrowed | 12935 | 8.2 -> 9.4 | +1.2 [+0.7, +1.6] | 314 / 464 | 8.4e-08 | 1.5e-06 | +1.2 (1e-06) | +1.4 (12757) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | Seen | in-image | 12935 | 7.8 -> 9.3 | +1.5 [+1.0, +2.0] | 290 / 486 | 2e-12 | 5.3e-11 | +1.5 (3.1e-11) | +1.7 (12757) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | Seen | invented | 12935 | 5.8 -> 6.4 | +0.6 [+0.1, +1.1] | 332 / 404 | 0.009 | 0.097 | +0.6 (0.071) | +0.7 (12757) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | Seen | off-list | 12935 | 0.3 -> 0.0 | -0.2 [-0.3, -0.1] | 33 / 2 | 3.7e-08 | 7.3e-07 | -0.2 (4.8e-07) | -0.2 (12757) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | Unseen | truncated | 12880 | 0.0 -> 1.3 | +1.3 [+1.1, +1.6] | 0 / 173 | 1.7e-52 | 5.8e-51 | +1.3 (4.7e-51) | - |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | Unseen | borrowed | 12880 | 9.9 -> 11.3 | +1.4 [+0.8, +1.9] | 344 / 518 | 3.4e-09 | 7.8e-08 | +1.4 (5.1e-08) | +1.6 (12707) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | Unseen | in-image | 12880 | 11.2 -> 12.6 | +1.4 [+0.7, +2.0] | 353 / 528 | 4.1e-09 | 9e-08 | +1.4 (5.7e-08) | +1.7 (12707) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | Unseen | invented | 12880 | 4.9 -> 5.4 | +0.5 [+0.1, +1.0] | 234 / 301 | 0.004 | 0.051 | +0.5 (0.039) | +0.6 (12707) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | single | Unseen | off-list | 12880 | 0.2 -> 0.0 | -0.2 [-0.3, -0.1] | 31 / 3 | 7.7e-07 | 1.2e-05 | -0.2 (8.4e-06) | -0.1 (12707) |

## (b) single (x) vs default (y), inside each model

| model | split | category | n | tolerant x -> y (%) | diff [95% CI] | b / c | p | Holm p | strict diff (Holm p) | tolerant diff, uncut (n) |
|---|---|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | Seen | truncated | 12935 | 1.1 -> 5.6 | +4.5 [+3.6, +5.4] | 95 / 679 | 1.5e-109 | 5.2e-108 | +4.5 (4.9e-108) | - |
| mimo-sft-2508 | Seen | borrowed | 12935 | 9.4 -> 11.3 | +1.9 [+1.3, +2.5] | 494 / 734 | 7.8e-12 | 2.2e-10 | +1.9 (1.3e-10) | +2.7 (12110) |
| mimo-sft-2508 | Seen | in-image | 12935 | 9.2 -> 8.9 | -0.3 [-0.9, +0.2] | 515 / 474 | 0.203 | 1.000 | -0.3 (0.908) | +0.2 (12110) |
| mimo-sft-2508 | Seen | invented | 12935 | 9.0 -> 8.7 | -0.3 [-1.0, +0.4] | 600 / 559 | 0.240 | 1.000 | -0.3 (0.908) | +0.1 (12110) |
| mimo-sft-2508 | Seen | off-list | 12935 | 0.4 -> 0.2 | -0.2 [-0.3, -0.1] | 52 / 27 | 0.007 | 0.066 | -0.3 (0.002) | -0.1 (12110) |
| mimo-sft-2508 | Unseen | truncated | 12880 | 1.0 -> 6.2 | +5.2 [+4.2, +6.2] | 92 / 758 | 4.7e-131 | 1.7e-129 | +5.2 (1.6e-129) | - |
| mimo-sft-2508 | Unseen | borrowed | 12880 | 10.8 -> 11.7 | +0.9 [+0.2, +1.6] | 628 / 745 | 0.002 | 0.023 | +0.9 (0.010) | +1.9 (11988) |
| mimo-sft-2508 | Unseen | in-image | 12880 | 13.3 -> 11.5 | -1.8 [-2.5, -1.1] | 718 / 484 | 1.6e-11 | 4.2e-10 | -1.8 (5e-10) | -1.3 (11988) |
| mimo-sft-2508 | Unseen | invented | 12880 | 9.1 -> 7.5 | -1.7 [-2.3, -1.0] | 665 / 451 | 1.6e-10 | 4.2e-09 | -1.6 (1.1e-08) | -1.1 (11988) |
| mimo-sft-2508 | Unseen | off-list | 12880 | 0.3 -> 0.1 | -0.2 [-0.3, -0.0] | 39 / 16 | 0.003 | 0.029 | -0.3 (0.00012) | -0.1 (11988) |
| mimo-rl-2508 | Seen | truncated | 12935 | 1.0 -> 11.2 | +10.3 [+9.1, +11.4] | 58 / 1384 | 0 | 0 | +10.3 (0) | - |
| mimo-rl-2508 | Seen | borrowed | 12935 | 9.5 -> 9.0 | -0.5 [-1.1, +0.1] | 524 / 459 | 0.041 | 0.371 | +2.3 (4.4e-20) | +1.5 (11422) |
| mimo-rl-2508 | Seen | in-image | 12935 | 7.8 -> 6.9 | -0.8 [-1.3, -0.4] | 369 / 261 | 1.9e-05 | 0.00033 | +1.9 (1.7e-18) | +0.1 (11422) |
| mimo-rl-2508 | Seen | invented | 12935 | 8.7 -> 7.8 | -0.9 [-1.6, -0.2] | 499 / 381 | 7.8e-05 | 0.001 | +2.4 (1.4e-25) | +0.2 (11422) |
| mimo-rl-2508 | Seen | off-list | 12935 | 0.0 -> 0.0 | +0.0 [-0.0, +0.0] | 2 / 2 | 1.000 | 1.000 | -26.3 (0) | +0.0 (11422) |
| mimo-rl-2508 | Unseen | truncated | 12880 | 1.2 -> 13.5 | +12.2 [+10.9, +13.6] | 84 / 1661 | 0 | 0 | +12.2 (0) | - |
| mimo-rl-2508 | Unseen | borrowed | 12880 | 10.5 -> 9.1 | -1.4 [-2.0, -0.8] | 639 / 458 | 5.1e-08 | 1.1e-06 | +1.9 (3.7e-13) | +0.5 (11061) |
| mimo-rl-2508 | Unseen | in-image | 12880 | 11.8 -> 9.4 | -2.5 [-3.1, -1.8] | 603 / 287 | 1.4e-26 | 4.3e-25 | +2.0 (7.6e-15) | -0.8 (11061) |
| mimo-rl-2508 | Unseen | invented | 12880 | 7.9 -> 6.0 | -1.9 [-2.5, -1.3] | 529 / 284 | 6.5e-18 | 2e-16 | +1.1 (4e-07) | -0.6 (11061) |
| mimo-rl-2508 | Unseen | off-list | 12880 | 0.0 -> 0.0 | -0.0 [-0.1, +0.1] | 4 / 3 | 1.000 | 1.000 | -30.3 (0) | +0.0 (11061) |
| qwen3vl-8b-instruct | Seen | truncated | 12935 | 0.0 -> 0.0 | +0.0 [+0.0, +0.0] | 0 / 0 | 1.000 | 1.000 | +0.0 (1.000) | - |
| qwen3vl-8b-instruct | Seen | borrowed | 12935 | 8.2 -> 8.8 | +0.5 [+0.2, +0.9] | 217 / 288 | 0.002 | 0.023 | +0.5 (0.013) | +0.5 (12935) |
| qwen3vl-8b-instruct | Seen | in-image | 12935 | 7.8 -> 6.8 | -1.0 [-1.5, -0.5] | 288 / 154 | 1.8e-10 | 4.6e-09 | -1.0 (3.8e-09) | -1.0 (12935) |
| qwen3vl-8b-instruct | Seen | invented | 12935 | 5.8 -> 5.0 | -0.9 [-1.3, -0.4] | 257 / 145 | 2.5e-08 | 5.6e-07 | -0.9 (2.6e-07) | -0.9 (12935) |
| qwen3vl-8b-instruct | Seen | off-list | 12935 | 0.3 -> 0.8 | +0.6 [+0.4, +0.8] | 10 / 83 | 1.8e-15 | 5.5e-14 | +0.6 (4.8e-15) | +0.6 (12935) |
| qwen3vl-8b-instruct | Unseen | truncated | 12880 | 0.0 -> 0.2 | +0.2 [+0.0, +0.3] | 0 / 20 | 1.9e-06 | 3.8e-05 | +0.2 (2.7e-05) | - |
| qwen3vl-8b-instruct | Unseen | borrowed | 12880 | 9.9 -> 10.3 | +0.4 [-0.1, +0.8] | 265 / 312 | 0.055 | 0.443 | +0.3 (0.422) | +0.4 (12860) |
| qwen3vl-8b-instruct | Unseen | in-image | 12880 | 11.2 -> 10.5 | -0.8 [-1.2, -0.3] | 306 / 208 | 1.8e-05 | 0.00032 | -0.9 (3.3e-06) | -0.7 (12860) |
| qwen3vl-8b-instruct | Unseen | invented | 12880 | 4.9 -> 4.4 | -0.5 [-0.9, -0.1] | 193 / 131 | 0.00068 | 0.009 | -0.5 (0.003) | -0.5 (12860) |
| qwen3vl-8b-instruct | Unseen | off-list | 12880 | 0.2 -> 0.6 | +0.4 [+0.2, +0.6] | 11 / 63 | 5.3e-10 | 1.3e-08 | +0.4 (3.8e-09) | +0.4 (12860) |
| qwen3vl-8b-thinking | Seen | truncated | 12935 | 1.4 -> 12.1 | +10.7 [+9.5, +12.0] | 72 / 1459 | 0 | 0 | +10.7 (0) | - |
| qwen3vl-8b-thinking | Seen | borrowed | 12935 | 9.4 -> 8.5 | -0.9 [-1.4, -0.5] | 445 / 323 | 1.2e-05 | 0.00023 | -0.9 (0.00015) | +0.5 (11298) |
| qwen3vl-8b-thinking | Seen | in-image | 12935 | 9.3 -> 7.0 | -2.3 [-2.9, -1.8] | 516 / 215 | 2.1e-29 | 6.8e-28 | -2.3 (6.4e-28) | -1.0 (11298) |
| qwen3vl-8b-thinking | Seen | invented | 12935 | 6.4 -> 5.2 | -1.1 [-1.7, -0.6] | 384 / 238 | 5.2e-09 | 1.2e-07 | -1.1 (9.4e-08) | -0.2 (11298) |
| qwen3vl-8b-thinking | Seen | off-list | 12935 | 0.0 -> 0.1 | +0.0 [+0.0, +0.1] | 1 / 7 | 0.070 | 0.492 | +0.0 (0.422) | +0.0 (11298) |
| qwen3vl-8b-thinking | Unseen | truncated | 12880 | 1.3 -> 13.9 | +12.6 [+11.2, +14.0] | 80 / 1702 | 0 | 0 | +12.6 (0) | - |
| qwen3vl-8b-thinking | Unseen | borrowed | 12880 | 11.3 -> 9.5 | -1.8 [-2.3, -1.2] | 552 / 325 | 1.7e-14 | 4.8e-13 | -1.8 (5.4e-13) | +0.1 (11005) |
| qwen3vl-8b-thinking | Unseen | in-image | 12880 | 12.6 -> 9.9 | -2.7 [-3.3, -2.1] | 608 / 264 | 5.4e-32 | 1.8e-30 | -2.7 (1.7e-30) | -0.7 (11005) |
| qwen3vl-8b-thinking | Unseen | invented | 12880 | 5.4 -> 4.7 | -0.8 [-1.2, -0.3] | 314 / 216 | 2.4e-05 | 0.00038 | -0.8 (0.00027) | +0.2 (11005) |
| qwen3vl-8b-thinking | Unseen | off-list | 12880 | 0.0 -> 0.0 | +0.0 [-0.0, +0.1] | 3 / 6 | 0.508 | 1.000 | +0.0 (1.000) | +0.0 (11005) |

## (c) B=A on the odd box B: reasoning vs non-reasoning version (x = non-reasoning)

| comparison | order | probe | split | n | tolerant x -> y (%) | diff [95% CI] | b / c | p | Holm p | strict diff (Holm p) | tolerant diff, uncut (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 -> mimo-rl-2508 | AAAAB | default | Seen | 168 | 26.2 -> 20.8 | -5.4 [-11.3, +0.0] | 15 / 6 | 0.078 | 0.940 | -6.5 (0.382) | -4.5 (157) |
| mimo-sft-2508 -> mimo-rl-2508 | AAAAB | default | Unseen | 334 | 34.1 -> 29.3 | -4.8 [-9.0, -0.3] | 37 / 21 | 0.048 | 0.623 | -7.8 (0.015) | -3.8 (293) |
| mimo-sft-2508 -> mimo-rl-2508 | AAAAB | single | Seen | 168 | 11.9 -> 12.5 | +0.6 [-3.6, +4.8] | 6 / 7 | 1.000 | 1.000 | -3.0 (1.000) | -0.6 (164) |
| mimo-sft-2508 -> mimo-rl-2508 | AAAAB | single | Unseen | 334 | 15.9 -> 18.9 | +3.0 [-0.6, +6.3] | 13 / 23 | 0.132 | 1.000 | -6.6 (0.008) | +3.1 (322) |
| mimo-sft-2508 -> mimo-rl-2508 | BAAAA | default | Seen | 168 | 21.4 -> 17.9 | -3.6 [-8.9, +1.8] | 14 / 8 | 0.286 | 1.000 | -4.2 (1.000) | -1.3 (152) |
| mimo-sft-2508 -> mimo-rl-2508 | BAAAA | default | Unseen | 334 | 34.1 -> 32.6 | -1.5 [-5.4, +2.4] | 27 / 22 | 0.568 | 1.000 | -2.1 (1.000) | -1.0 (304) |
| mimo-sft-2508 -> mimo-rl-2508 | BAAAA | single | Seen | 168 | 11.9 -> 16.1 | +4.2 [-0.6, +8.9] | 4 / 11 | 0.118 | 1.000 | +0.0 (1.000) | +3.6 (165) |
| mimo-sft-2508 -> mimo-rl-2508 | BAAAA | single | Unseen | 334 | 21.0 -> 24.0 | +3.0 [-0.3, +6.3] | 12 / 22 | 0.121 | 1.000 | -4.2 (0.488) | +2.8 (326) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | AAAAB | default | Seen | 168 | 26.8 -> 25.6 | -1.2 [-7.7, +5.4] | 18 / 16 | 0.864 | 1.000 | -1.2 (1.000) | +0.0 (158) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | AAAAB | default | Unseen | 334 | 35.9 -> 32.0 | -3.9 [-8.1, +0.3] | 34 / 21 | 0.105 | 1.000 | -3.9 (0.943) | -1.4 (296) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | AAAAB | single | Seen | 168 | 14.9 -> 17.9 | +3.0 [-1.2, +7.7] | 5 / 10 | 0.302 | 1.000 | +3.0 (1.000) | +3.6 (166) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | AAAAB | single | Unseen | 334 | 20.1 -> 26.6 | +6.6 [+2.7, +10.5] | 12 / 34 | 0.002 | 0.025 | +6.6 (0.021) | +6.7 (327) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | BAAAA | default | Seen | 168 | 18.5 -> 22.0 | +3.6 [-2.4, +8.9] | 10 / 16 | 0.327 | 1.000 | +3.6 (1.000) | +5.2 (155) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | BAAAA | default | Unseen | 334 | 25.1 -> 33.2 | +8.1 [+3.6, +12.3] | 16 / 43 | 0.00058 | 0.009 | +8.1 (0.009) | +10.3 (302) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | BAAAA | single | Seen | 168 | 18.5 -> 19.6 | +1.2 [-4.2, +6.5] | 10 / 12 | 0.832 | 1.000 | +1.2 (1.000) | +1.8 (166) |
| qwen3vl-8b-instruct -> qwen3vl-8b-thinking | BAAAA | single | Unseen | 334 | 22.8 -> 27.8 | +5.1 [+1.5, +9.0] | 13 / 30 | 0.014 | 0.192 | +5.1 (0.165) | +5.2 (328) |

## (d) B=A on the odd box B: single (x) vs default (y), inside each model

| model | order | split | n | tolerant x -> y (%) | diff [95% CI] | b / c | p | Holm p | strict diff (Holm p) | tolerant diff, uncut (n) |
|---|---|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | AAAAB | Seen | 168 | 11.9 -> 26.2 | +14.3 [+8.3, +20.2] | 4 / 28 | 1.9e-05 | 0.00023 | +14.9 (0.00012) | +13.6 (162) |
| mimo-sft-2508 | AAAAB | Unseen | 334 | 15.9 -> 34.1 | +18.3 [+14.1, +22.8] | 5 / 66 | 1.2e-14 | 1.9e-13 | +18.3 (1.9e-13) | +18.9 (317) |
| mimo-sft-2508 | BAAAA | Seen | 168 | 11.9 -> 21.4 | +9.5 [+4.2, +14.3] | 3 / 19 | 0.00086 | 0.008 | +9.5 (0.007) | +8.7 (161) |
| mimo-sft-2508 | BAAAA | Unseen | 334 | 21.0 -> 34.1 | +13.2 [+8.7, +17.7] | 12 / 56 | 6.2e-08 | 8.7e-07 | +13.5 (4.5e-07) | +13.4 (321) |
| mimo-rl-2508 | AAAAB | Seen | 168 | 12.5 -> 20.8 | +8.3 [+3.6, +13.1] | 3 / 17 | 0.003 | 0.021 | +11.3 (0.001) | +8.9 (158) |
| mimo-rl-2508 | AAAAB | Unseen | 334 | 18.9 -> 29.3 | +10.5 [+6.0, +15.0] | 14 / 49 | 1.1e-05 | 0.00014 | +17.1 (4.5e-11) | +11.9 (293) |
| mimo-rl-2508 | BAAAA | Seen | 168 | 16.1 -> 17.9 | +1.8 [-3.0, +6.0] | 6 / 9 | 0.607 | 1.000 | +5.4 (0.141) | +3.8 (156) |
| mimo-rl-2508 | BAAAA | Unseen | 334 | 24.0 -> 32.6 | +8.7 [+4.5, +13.2] | 14 / 43 | 0.00015 | 0.002 | +15.6 (7.5e-10) | +9.4 (307) |
| qwen3vl-8b-instruct | AAAAB | Seen | 168 | 14.9 -> 26.8 | +11.9 [+6.5, +17.9] | 3 / 23 | 8.8e-05 | 0.00097 | +11.9 (0.00088) | +11.9 (168) |
| qwen3vl-8b-instruct | AAAAB | Unseen | 334 | 20.1 -> 35.9 | +15.9 [+11.7, +20.1] | 3 / 56 | 1.2e-13 | 1.8e-12 | +15.9 (1.8e-12) | +15.9 (334) |
| qwen3vl-8b-instruct | BAAAA | Seen | 168 | 18.5 -> 18.5 | +0.0 [-3.6, +3.6] | 5 / 5 | 1.000 | 1.000 | +0.0 (1.000) | +0.0 (168) |
| qwen3vl-8b-instruct | BAAAA | Unseen | 334 | 22.8 -> 25.1 | +2.4 [-0.9, +5.7] | 12 / 20 | 0.215 | 0.861 | +2.4 (0.646) | +2.4 (334) |
| qwen3vl-8b-thinking | AAAAB | Seen | 168 | 17.9 -> 25.6 | +7.7 [+2.4, +13.1] | 5 / 18 | 0.011 | 0.074 | +7.7 (0.074) | +8.3 (157) |
| qwen3vl-8b-thinking | AAAAB | Unseen | 334 | 26.6 -> 32.0 | +5.4 [+1.2, +9.6] | 17 / 35 | 0.018 | 0.088 | +5.4 (0.088) | +7.8 (294) |
| qwen3vl-8b-thinking | BAAAA | Seen | 168 | 19.6 -> 22.0 | +2.4 [-3.0, +7.7] | 9 / 13 | 0.523 | 1.000 | +2.4 (1.000) | +3.9 (155) |
| qwen3vl-8b-thinking | BAAAA | Unseen | 334 | 27.8 -> 33.2 | +5.4 [+1.8, +9.6] | 14 / 32 | 0.011 | 0.074 | +5.4 (0.074) | +7.4 (299) |

