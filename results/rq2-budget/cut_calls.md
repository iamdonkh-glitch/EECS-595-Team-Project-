# RQ2 finer direction 2: calls cut at 8,192 tokens

## 1. Do cut traces end in a loop? (RQ1 Default runs)

Verbatim loop: the last 200 characters occur at least twice more in the 4,000 before them. Repetitive: the last 3,000 characters compress to under 16%. Reference: traces that finished on their own after more than 2,000 thinking tokens.

| model | traces | n | verbatim loop % | repetitive % | either % |
|---|---|---|---|---|---|
| MiMo-VL-7B-SFT | cut at 8,192 | 306 | 72.9 | 79.7 | 87.9 |
| MiMo-VL-7B-SFT | finished, >2,000 tokens | 83 | 0.0 | 7.2 | 7.2 |
| MiMo-VL-7B-RL | cut at 8,192 | 638 | 48.3 | 54.2 | 67.2 |
| MiMo-VL-7B-RL | finished, >2,000 tokens | 824 | 0.0 | 3.6 | 3.6 |
| Qwen3-VL-8B-Thinking | cut at 8,192 | 672 | 74.1 | 71.0 | 83.5 |
| Qwen3-VL-8B-Thinking | finished, >2,000 tokens | 256 | 0.0 | 2.3 | 2.3 |

## 2. Rerun of a sample with max_tokens 24,576

20 random cut calls per model and split (seed: model and split), greedy, L40S. Ends before 8,192 = the fresh generation took another path (GPU nondeterminism); 8,192-24,576 = it used the extra tokens; cut again = still running at 24,576. Accuracy counts objects of calls cut again as wrong. Loop status is that of the RQ1 trace.

| model | n | ends < 8,192 | ends 8,192–24,576 | cut again | cut again, RQ1 trace looped | per-object acc. % | Adversarial n | B acc. % | B = A % |
|---|---|---|---|---|---|---|---|---|---|
| MiMo-VL-7B-SFT | 40 | 15 | 0 | 25 | 23/25 | 23.5 | 2 | 0.0 | 0.0 |
| MiMo-VL-7B-RL | 40 | 12 | 1 | 27 | 17/27 | 16.0 | 3 | 0.0 | 0.0 |
| Qwen3-VL-8B-Thinking | 40 | 13 | 0 | 27 | 20/27 | 17.0 | 2 | 50.0 | 0.0 |
