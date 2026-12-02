# RQ2 finer direction 4: are inertia errors stable across samples?

Default probe, all Adversarial items (AAAAB and BAAAA), 5 samples per item at temperature 0.7 (seeds 0–4; the model card's other settings: top_p 0.95, and top_k 20 for Qwen), L40S. k = number of an item's 5 samples that label B with the A class; a cut call is wrong and never B = A. CIs: 95% bootstrap over images.

**Repeat** = P(B = A in another sample of the same item | B = A in one sample). If inertia errors were independent draws at one rate for all items, repeat would equal the mean B = A rate; if an item that errs once erred every time, repeat would be 100%. **Other order** = the same, for a sample of the same image in the other order (AAAAB vs BAAAA).

## 1. Seen and Unseen pooled

| model | split | items | B acc. % | B = A % [CI] | cut % | repeat % [CI] | other order % [CI] | ICC |
|---|---|---|---|---|---|---|---|---|
| MiMo-VL-7B-SFT | both | 1004 | 45.1 | 29.9 [26.7, 33.1] | 1.4 | 75.5 [72.3, 78.2] | 66.6 [62.0, 70.4] | 0.65 |
| MiMo-VL-7B-RL | both | 1004 | 47.9 | 27.8 [24.5, 31.1] | 4.8 | 82.7 [79.9, 85.3] | 69.4 [64.6, 74.0] | 0.76 |
| Qwen3-VL-8B-Thinking | both | 1004 | 47.9 | 31.5 [28.1, 35.1] | 0.8 | 83.6 [80.7, 86.1] | 77.5 [73.4, 81.0] | 0.76 |

## 2. By split

| model | split | items | B acc. % | B = A % [CI] | cut % | repeat % [CI] | other order % [CI] | ICC |
|---|---|---|---|---|---|---|---|---|
| MiMo-VL-7B-SFT | Seen | 336 | 51.3 | 23.3 [18.3, 28.6] | 1.1 | 71.6 [64.0, 77.7] | 69.3 [61.0, 75.8] | 0.63 |
| MiMo-VL-7B-SFT | Unseen | 668 | 41.9 | 33.2 [29.1, 36.9] | 1.6 | 76.9 [73.6, 80.1] | 65.6 [60.5, 70.4] | 0.66 |
| MiMo-VL-7B-RL | Seen | 336 | 55.4 | 19.9 [14.9, 25.4] | 3.4 | 80.0 [72.6, 85.6] | 75.0 [65.5, 82.2] | 0.75 |
| MiMo-VL-7B-RL | Unseen | 668 | 44.1 | 31.8 [28.2, 35.8] | 5.5 | 83.5 [80.6, 86.3] | 67.7 [61.7, 73.0] | 0.76 |
| Qwen3-VL-8B-Thinking | Seen | 336 | 53.0 | 25.7 [20.1, 31.3] | 0.7 | 81.0 [74.9, 85.8] | 74.7 [66.3, 81.2] | 0.74 |
| Qwen3-VL-8B-Thinking | Unseen | 668 | 45.4 | 34.5 [30.1, 38.8] | 0.8 | 84.5 [81.6, 87.4] | 78.5 [74.1, 82.5] | 0.76 |

## 3. How many of the 5 samples label B with A (Seen and Unseen pooled)

Share of items with k = 0 … 5; in brackets, the share expected if every item had the model's mean rate (binomial).

| model | k = 0 | k = 1 | k = 2 | k = 3 | k = 4 | k = 5 | B = A answers on items with k ≥ 4 |
|---|---|---|---|---|---|---|---|
| MiMo-VL-7B-SFT | 54.5 (17.0) | 9.2 (36.1) | 7.9 (30.8) | 4.7 (13.1) | 8.6 (2.8) | 15.2 (0.2) | 73.9 (8.3) |
| MiMo-VL-7B-RL | 61.8 (19.6) | 6.9 (37.7) | 3.8 (29.1) | 3.2 (11.2) | 6.8 (2.2) | 17.6 (0.2) | 82.8 (6.8) |
| Qwen3-VL-8B-Thinking | 57.5 (15.0) | 6.5 (34.6) | 4.9 (31.9) | 4.7 (14.7) | 5.1 (3.4) | 21.4 (0.3) | 80.8 (9.6) |

## 4. Against the RQ1 greedy run (Seen and Unseen pooled)

Items grouped by the greedy RQ1 Default answer for B (A40 for MiMo, H100 for Qwen); mean B = A rate over their 5 samples, and the share of items with B = A in at least 3 of 5 samples.

| model | greedy B = A: items | sample B = A % | ≥ 3 of 5 % | greedy other answer: items | sample B = A % | ≥ 3 of 5 % | greedy cut: items | sample B = A % |
|---|---|---|---|---|---|---|---|---|
| MiMo-VL-7B-SFT | 308 | 77.3 | 80.5 | 665 | 8.5 | 5.1 | 31 | 17.4 |
| MiMo-VL-7B-RL | 272 | 82.6 | 85.7 | 654 | 6.0 | 4.4 | 78 | 20.3 |
| Qwen3-VL-8B-Thinking | 298 | 86.2 | 89.3 | 613 | 5.8 | 3.9 | 93 | 25.8 |
