# Think-answer consistency (Adversarial, B object)

Files: the RQ1 Adversarial default files of the three thinking models (see README).

Answer = tolerant parse; a cut call is wrong. Groups follow the reading rule in analysis/think_answer.py; its accuracy comes from the hand check.

| model | budget | n B | answer right | trace right | trace wrong, answer right | trace right, answer wrong | trace wrong, answer wrong | never names | cut, no answer | B=A answers | of those, trace final = B | revised A→B | revised B→A |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mimo-rl-2508 | None | 1004 | 47.0% | 438 (43.6%) | 32 (3.2%) | 3 (0.3%) | 441 (43.9%) | 12 (1.2%) | 78 (7.8%) | 272 | 1 | 29 | 33 |
| mimo-sft-2508 | None | 1004 | 45.2% | 446 (44.4%) | 8 (0.8%) | 2 (0.2%) | 505 (50.3%) | 12 (1.2%) | 31 (3.1%) | 308 | 1 | 6 | 11 |
| qwen3vl-8b-thinking | None | 1004 | 45.0% | 419 (41.7%) | 31 (3.1%) | 4 (0.4%) | 431 (42.9%) | 26 (2.6%) | 93 (9.3%) | 298 | 3 | 11 | 31 |

| model | budget | split | n B | answer right | trace right | trace wrong, answer right | trace right, answer wrong | trace wrong, answer wrong | never names | cut, no answer | B=A answers | of those, trace final = B | revised A→B | revised B→A |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mimo-rl-2508 | None | train | 336 | 54.2% | 166 (49.4%) | 14 (4.2%) | 2 (0.6%) | 128 (38.1%) | 5 (1.5%) | 21 (6.2%) | 65 | 0 | 4 | 14 |
| mimo-rl-2508 | None | validation | 668 | 43.4% | 272 (40.7%) | 18 (2.7%) | 1 (0.1%) | 313 (46.9%) | 7 (1.0%) | 57 (8.5%) | 207 | 1 | 25 | 19 |
| mimo-sft-2508 | None | train | 336 | 51.5% | 170 (50.6%) | 3 (0.9%) | 0 (0.0%) | 153 (45.5%) | 2 (0.6%) | 8 (2.4%) | 80 | 0 | 2 | 3 |
| mimo-sft-2508 | None | validation | 668 | 42.1% | 276 (41.3%) | 5 (0.7%) | 2 (0.3%) | 352 (52.7%) | 10 (1.5%) | 23 (3.4%) | 228 | 1 | 4 | 8 |
| qwen3vl-8b-thinking | None | train | 336 | 52.1% | 163 (48.5%) | 11 (3.3%) | 0 (0.0%) | 134 (39.9%) | 5 (1.5%) | 23 (6.8%) | 80 | 0 | 2 | 11 |
| qwen3vl-8b-thinking | None | validation | 668 | 41.5% | 256 (38.3%) | 20 (3.0%) | 4 (0.6%) | 297 (44.5%) | 21 (3.1%) | 70 (10.5%) | 218 | 3 | 9 | 20 |

| model | budget | order | n B | answer right | trace right | trace wrong, answer right | trace right, answer wrong | trace wrong, answer wrong | never names | cut, no answer | B=A answers | of those, trace final = B | revised A→B | revised B→A |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mimo-rl-2508 | None | AAAAB | 502 | 47.0% | 222 (44.2%) | 13 (2.6%) | 3 (0.6%) | 215 (42.8%) | 5 (1.0%) | 44 (8.8%) | 133 | 1 | 14 | 12 |
| mimo-rl-2508 | None | BAAAA | 502 | 47.0% | 216 (43.0%) | 19 (3.8%) | 0 (0.0%) | 226 (45.0%) | 7 (1.4%) | 34 (6.8%) | 139 | 0 | 15 | 21 |
| mimo-sft-2508 | None | AAAAB | 502 | 43.8% | 218 (43.4%) | 2 (0.4%) | 1 (0.2%) | 258 (51.4%) | 7 (1.4%) | 16 (3.2%) | 158 | 1 | 3 | 3 |
| mimo-sft-2508 | None | BAAAA | 502 | 46.6% | 228 (45.4%) | 6 (1.2%) | 1 (0.2%) | 247 (49.2%) | 5 (1.0%) | 15 (3.0%) | 150 | 0 | 3 | 8 |
| qwen3vl-8b-thinking | None | AAAAB | 502 | 44.2% | 213 (42.4%) | 8 (1.6%) | 0 (0.0%) | 220 (43.8%) | 13 (2.6%) | 48 (9.6%) | 150 | 0 | 5 | 9 |
| qwen3vl-8b-thinking | None | BAAAA | 502 | 45.8% | 206 (41.0%) | 23 (4.6%) | 4 (0.8%) | 211 (42.0%) | 13 (2.6%) | 45 (9.0%) | 148 | 3 | 6 | 22 |

