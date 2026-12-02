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
