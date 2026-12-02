# Think-answer consistency (Adversarial, B object)

Files: the RQ1 Adversarial default files of the three thinking models (see README).

Answer = tolerant parse; a cut call is wrong. Groups follow the reading rule in analysis/think_answer.py; its accuracy comes from the hand check.

| model | budget | n B | answer right | trace right | trace wrong, answer right | trace right, answer wrong | trace wrong, answer wrong | never names | cut, no answer | B=A answers | of those, trace final = B | revised A→B | revised B→A | trace final = answer |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mimo-rl-2508 | 8192 | 1004 | 48.8% | 458 (45.6%) | 29 (2.9%) | 4 (0.4%) | 473 (47.1%) | 18 (1.8%) | 22 (2.2%) | 292 | 2 | 22 | 26 | 914/963 (94.9%) |
| mimo-sft-2508 | 8192 | 1004 | 46.4% | 455 (45.3%) | 11 (1.1%) | 3 (0.3%) | 519 (51.7%) | 16 (1.6%) | 0 (0.0%) | 311 | 1 | 3 | 6 | 958/988 (97.0%) |
| qwen3vl-8b-thinking | 8192 | 1004 | 48.4% | 448 (44.6%) | 35 (3.5%) | 5 (0.5%) | 482 (48.0%) | 34 (3.4%) | 0 (0.0%) | 323 | 2 | 14 | 33 | 898/970 (92.6%) |

| model | budget | split | n B | answer right | trace right | trace wrong, answer right | trace right, answer wrong | trace wrong, answer wrong | never names | cut, no answer | B=A answers | of those, trace final = B | revised A→B | revised B→A | trace final = answer |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mimo-rl-2508 | 8192 | train | 336 | 55.7% | 174 (51.8%) | 11 (3.3%) | 3 (0.9%) | 135 (40.2%) | 5 (1.5%) | 8 (2.4%) | 70 | 1 | 5 | 10 | 302/323 (93.5%) |
| mimo-rl-2508 | 8192 | validation | 668 | 45.4% | 284 (42.5%) | 18 (2.7%) | 1 (0.1%) | 338 (50.6%) | 13 (1.9%) | 14 (2.1%) | 222 | 1 | 17 | 16 | 612/640 (95.6%) |
| mimo-sft-2508 | 8192 | train | 336 | 52.4% | 170 (50.6%) | 6 (1.8%) | 1 (0.3%) | 157 (46.7%) | 2 (0.6%) | 0 (0.0%) | 84 | 0 | 2 | 1 | 326/334 (97.6%) |
| mimo-sft-2508 | 8192 | validation | 668 | 43.4% | 285 (42.7%) | 5 (0.7%) | 2 (0.3%) | 362 (54.2%) | 14 (2.1%) | 0 (0.0%) | 227 | 1 | 1 | 5 | 632/654 (96.6%) |
| qwen3vl-8b-thinking | 8192 | train | 336 | 54.5% | 168 (50.0%) | 13 (3.9%) | 2 (0.6%) | 145 (43.2%) | 8 (2.4%) | 0 (0.0%) | 83 | 1 | 2 | 14 | 299/328 (91.2%) |
| qwen3vl-8b-thinking | 8192 | validation | 668 | 45.4% | 280 (41.9%) | 22 (3.3%) | 3 (0.4%) | 337 (50.4%) | 26 (3.9%) | 0 (0.0%) | 240 | 1 | 12 | 19 | 599/642 (93.3%) |

| model | budget | order | n B | answer right | trace right | trace wrong, answer right | trace right, answer wrong | trace wrong, answer wrong | never names | cut, no answer | B=A answers | of those, trace final = B | revised A→B | revised B→A | trace final = answer |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mimo-rl-2508 | 8192 | AAAAB | 502 | 48.2% | 230 (45.8%) | 11 (2.2%) | 4 (0.8%) | 233 (46.4%) | 10 (2.0%) | 14 (2.8%) | 149 | 2 | 10 | 12 | 457/477 (95.8%) |
| mimo-rl-2508 | 8192 | BAAAA | 502 | 49.4% | 228 (45.4%) | 18 (3.6%) | 0 (0.0%) | 240 (47.8%) | 8 (1.6%) | 8 (1.6%) | 143 | 0 | 12 | 14 | 457/486 (94.0%) |
| mimo-sft-2508 | 8192 | AAAAB | 502 | 45.4% | 222 (44.2%) | 6 (1.2%) | 3 (0.6%) | 261 (52.0%) | 10 (2.0%) | 0 (0.0%) | 153 | 1 | 1 | 1 | 473/492 (96.1%) |
| mimo-sft-2508 | 8192 | BAAAA | 502 | 47.4% | 233 (46.4%) | 5 (1.0%) | 0 (0.0%) | 258 (51.4%) | 6 (1.2%) | 0 (0.0%) | 158 | 0 | 2 | 5 | 485/496 (97.8%) |
| qwen3vl-8b-thinking | 8192 | AAAAB | 502 | 47.2% | 223 (44.4%) | 12 (2.4%) | 3 (0.6%) | 244 (48.6%) | 20 (4.0%) | 0 (0.0%) | 166 | 2 | 5 | 10 | 453/482 (94.0%) |
| qwen3vl-8b-thinking | 8192 | BAAAA | 502 | 49.6% | 225 (44.8%) | 23 (4.6%) | 2 (0.4%) | 238 (47.4%) | 14 (2.8%) | 0 (0.0%) | 157 | 0 | 9 | 23 | 445/488 (91.2%) |

