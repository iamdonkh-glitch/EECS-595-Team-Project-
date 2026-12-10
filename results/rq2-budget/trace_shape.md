# RQ2 finer directions 1 and 3: trace length and trace shape

Files: the RQ1 default files of the three thinking models (see README).

## 1. Natural thinking length vs correctness (RQ1 runs, 8,192-token cap)

Quintiles of thinking tokens per model over uncut calls (Adversarial and Heterogeneous together); cut calls are their own bin and are wrong. B = A: B answered with the A class.

| model | thinking tokens | Adv. images | B accuracy % | B = A % | Het. images | Het. per-object acc. % |
|---|---|---|---|---|---|---|
| MiMo-VL-7B-SFT | 48–118 | 188 | 39.9 | 44.7 | 110 | 59.1 |
| MiMo-VL-7B-SFT | 118–147 | 170 | 50.6 | 29.4 | 120 | 57.7 |
| MiMo-VL-7B-SFT | 147–197 | 235 | 49.4 | 33.6 | 54 | 54.1 |
| MiMo-VL-7B-SFT | 197–297 | 211 | 49.8 | 26.5 | 78 | 52.3 |
| MiMo-VL-7B-SFT | 297–6171 | 169 | 42.6 | 23.1 | 123 | 43.6 |
| MiMo-VL-7B-SFT | cut at 8,192 | 31 | 0.0 | 0.0 | 73 | 0.0 |
| MiMo-VL-7B-RL | 48–223 | 208 | 47.6 | 42.3 | 65 | 70.5 |
| MiMo-VL-7B-RL | 223–439 | 200 | 53.0 | 28.5 | 71 | 64.5 |
| MiMo-VL-7B-RL | 439–917 | 183 | 60.7 | 21.9 | 88 | 60.5 |
| MiMo-VL-7B-RL | 917–1910 | 166 | 51.8 | 22.9 | 106 | 52.1 |
| MiMo-VL-7B-RL | 1910–8016 | 169 | 41.4 | 29.0 | 103 | 50.7 |
| MiMo-VL-7B-RL | cut at 8,192 | 78 | 0.0 | 0.0 | 125 | 0.0 |
| Qwen3-VL-8B-Thinking | 73–224 | 191 | 24.6 | 68.1 | 78 | 73.1 |
| Qwen3-VL-8B-Thinking | 224–309 | 188 | 52.7 | 32.4 | 81 | 64.7 |
| Qwen3-VL-8B-Thinking | 309–488 | 192 | 66.1 | 16.1 | 76 | 60.3 |
| Qwen3-VL-8B-Thinking | 488–872 | 176 | 56.2 | 18.2 | 93 | 58.5 |
| Qwen3-VL-8B-Thinking | 872–6548 | 164 | 48.8 | 26.8 | 105 | 53.5 |
| Qwen3-VL-8B-Thinking | cut at 8,192 | 93 | 0.0 | 0.0 | 125 | 0.0 |

## 2. Where B gets its label, and box order (RQ1 runs, Adversarial, uncut calls)

In order = the first mentions of boxes 1–5 all appear, in the order 1, 2, 3, 4, 5. Positions are shares of the trace length (median). 'B after A boxes' (AAAAB only) = box 5's first reading comes after all four A boxes were mentioned.

| model | order | n | all 5 boxes mentioned % | in order % | B first reading, position | B final reading, position | B after A boxes % | B = A, in order | B = A, not in order |
|---|---|---|---|---|---|---|---|---|---|
| MiMo-VL-7B-SFT | AAAAB | 486 | 98.4 | 91.4 | 0.50 | 0.96 | 95.0 | 33.1% (n=444) | 26.2% (n=42) |
| MiMo-VL-7B-SFT | BAAAA | 487 | 98.8 | 96.5 | 0.08 | 0.75 | – | 29.8% (n=470) | 58.8% (n=17) |
| MiMo-VL-7B-RL | AAAAB | 458 | 99.1 | 56.8 | 0.26 | 0.97 | 77.7 | 33.5% (n=260) | 23.2% (n=198) |
| MiMo-VL-7B-RL | BAAAA | 468 | 98.9 | 63.0 | 0.03 | 0.94 | – | 29.2% (n=295) | 30.6% (n=173) |
| Qwen3-VL-8B-Thinking | AAAAB | 454 | 97.1 | 93.4 | 0.40 | 0.94 | 96.4 | 32.5% (n=424) | 40.0% (n=30) |
| Qwen3-VL-8B-Thinking | BAAAA | 457 | 97.2 | 93.9 | 0.07 | 0.92 | – | 30.5% (n=429) | 60.7% (n=28) |

