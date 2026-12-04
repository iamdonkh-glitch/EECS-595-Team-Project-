# RQ3 Figure 3: correctness and B=A by object covariate

Files (32): rq1_mimo-rl-2508_adversarial_default_train.jsonl, rq1_mimo-rl-2508_adversarial_default_validation.jsonl, rq1_mimo-rl-2508_adversarial_single_train.jsonl, rq1_mimo-rl-2508_adversarial_single_validation.jsonl, rq1_mimo-rl-2508_default_train.jsonl, rq1_mimo-rl-2508_default_validation.jsonl, rq1_mimo-rl-2508_single_train.jsonl, rq1_mimo-rl-2508_single_validation.jsonl, rq1_mimo-sft-2508_adversarial_default_train.jsonl, rq1_mimo-sft-2508_adversarial_default_validation.jsonl, rq1_mimo-sft-2508_adversarial_single_train.jsonl, rq1_mimo-sft-2508_adversarial_single_validation.jsonl, rq1_mimo-sft-2508_default_train.jsonl, rq1_mimo-sft-2508_default_validation.jsonl, rq1_mimo-sft-2508_single_train.jsonl, rq1_mimo-sft-2508_single_validation.jsonl, rq1_qwen3vl-8b-instruct_adversarial_default_train.jsonl, rq1_qwen3vl-8b-instruct_adversarial_default_validation.jsonl, rq1_qwen3vl-8b-instruct_adversarial_single_train.jsonl, rq1_qwen3vl-8b-instruct_adversarial_single_validation.jsonl, rq1_qwen3vl-8b-instruct_default_train.jsonl, rq1_qwen3vl-8b-instruct_default_validation.jsonl, rq1_qwen3vl-8b-instruct_single_train.jsonl, rq1_qwen3vl-8b-instruct_single_validation.jsonl, rq1_qwen3vl-8b-thinking_adversarial_default_train.jsonl, rq1_qwen3vl-8b-thinking_adversarial_default_validation.jsonl, rq1_qwen3vl-8b-thinking_adversarial_single_train.jsonl, rq1_qwen3vl-8b-thinking_adversarial_single_validation.jsonl, rq1_qwen3vl-8b-thinking_default_train.jsonl, rq1_qwen3vl-8b-thinking_default_validation.jsonl, rq1_qwen3vl-8b-thinking_single_train.jsonl, rq1_qwen3vl-8b-thinking_single_validation.jsonl

Logistic regressions fitted by GEE with the picture as the group (exchangeable working correlation, cluster-robust SEs). Odds ratios per 1 SD for z_ terms, per rank step for `rank` (1 = largest box), and for single_correct = 1 vs 0. Subset, split and source enter as fixed effects (not shown; in the CSV). Frequency: training images with the class (COCO 2017 train; full ADE20K index), log10, z-scored within each source.

## (a) Correct

| model | probe | sample | n (groups) | size (log) | area rank | centre distance | frequency (log) | correct alone |
|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | default | all objects | 25815 (3608) | 1.01 [0.96, 1.06] | 0.93 [0.91, 0.96]* | 0.95 [0.92, 0.98]* | - | - |
| mimo-sft-2508 | default | objects with a count, with frequency | 25815 (3608) | 0.97 [0.92, 1.03] | 0.93 [0.91, 0.96]* | 0.94 [0.91, 0.96]* | 1.32 [1.26, 1.38]* | - |
| mimo-sft-2508 | default | objects with a count except person, with frequency | 21125 (3486) | 1.02 [0.96, 1.08] | 0.95 [0.92, 0.97]* | 0.96 [0.93, 0.99]* | 0.95 [0.91, 1.00]* | - |
| mimo-sft-2508 | default | COCO objects, with frequency | 12300 (1772) | 0.95 [0.88, 1.02] | 0.93 [0.90, 0.97]* | 0.89 [0.85, 0.94]* | 1.46 [1.37, 1.56]* | - |
| mimo-sft-2508 | default | ADE objects with a count, with frequency | 13515 (1836) | 1.00 [0.93, 1.07] | 0.93 [0.90, 0.97]* | 0.96 [0.92, 1.00]* | 1.22 [1.15, 1.30]* | - |
| mimo-sft-2508 | default | all objects, with single-object correctness | 25815 (3608) | 1.02 [0.97, 1.08] | 0.97 [0.94, 1.00]* | 0.95 [0.92, 0.98]* | - | 9.74 [8.97, 10.58]* |
| mimo-sft-2508 | single | all objects | 25815 (3608) | 1.00 [0.94, 1.05] | 0.92 [0.89, 0.95]* | 0.97 [0.93, 1.00]* | - | - |
| mimo-sft-2508 | single | objects with a count, with frequency | 25815 (3608) | 0.99 [0.93, 1.04] | 0.92 [0.89, 0.95]* | 0.96 [0.93, 1.00]* | 1.09 [1.05, 1.14]* | - |
| mimo-sft-2508 | single | objects with a count except person, with frequency | 21125 (3486) | 1.01 [0.96, 1.08] | 0.92 [0.89, 0.95]* | 0.98 [0.95, 1.02] | 0.92 [0.87, 0.96]* | - |
| mimo-sft-2508 | single | COCO objects, with frequency | 12300 (1772) | 0.90 [0.83, 0.98]* | 0.88 [0.84, 0.92]* | 0.95 [0.90, 1.00] | 0.97 [0.91, 1.03] | - |
| mimo-sft-2508 | single | ADE objects with a count, with frequency | 13515 (1836) | 1.07 [0.99, 1.15] | 0.95 [0.91, 0.99]* | 0.96 [0.92, 1.01] | 1.18 [1.11, 1.25]* | - |
| mimo-rl-2508 | default | all objects | 25815 (3608) | 1.05 [1.00, 1.10] | 0.95 [0.93, 0.98]* | 0.96 [0.93, 0.98]* | - | - |
| mimo-rl-2508 | default | objects with a count, with frequency | 25815 (3608) | 1.01 [0.96, 1.06] | 0.95 [0.93, 0.98]* | 0.94 [0.92, 0.97]* | 1.33 [1.28, 1.40]* | - |
| mimo-rl-2508 | default | objects with a count except person, with frequency | 21125 (3486) | 1.06 [1.01, 1.12]* | 0.96 [0.94, 0.99]* | 0.98 [0.95, 1.01] | 1.00 [0.95, 1.04] | - |
| mimo-rl-2508 | default | COCO objects, with frequency | 12300 (1772) | 0.92 [0.86, 0.99]* | 0.93 [0.89, 0.96]* | 0.90 [0.87, 0.94]* | 1.44 [1.35, 1.53]* | - |
| mimo-rl-2508 | default | ADE objects with a count, with frequency | 13515 (1836) | 1.10 [1.03, 1.18]* | 0.97 [0.94, 1.01] | 0.96 [0.93, 1.00] | 1.26 [1.18, 1.34]* | - |
| mimo-rl-2508 | default | all objects, with single-object correctness | 25815 (3608) | 1.07 [1.02, 1.13]* | 0.98 [0.95, 1.01] | 0.97 [0.94, 1.00]* | - | 11.79 [10.77, 12.90]* |
| mimo-rl-2508 | single | all objects | 25815 (3608) | 1.00 [0.94, 1.06] | 0.93 [0.90, 0.96]* | 0.94 [0.91, 0.98]* | - | - |
| mimo-rl-2508 | single | objects with a count, with frequency | 25815 (3608) | 0.98 [0.92, 1.03] | 0.93 [0.90, 0.96]* | 0.93 [0.90, 0.97]* | 1.21 [1.16, 1.27]* | - |
| mimo-rl-2508 | single | objects with a count except person, with frequency | 21125 (3486) | 1.03 [0.97, 1.09] | 0.94 [0.91, 0.97]* | 0.97 [0.93, 1.00] | 0.95 [0.90, 1.00] | - |
| mimo-rl-2508 | single | COCO objects, with frequency | 12300 (1772) | 0.87 [0.81, 0.95]* | 0.90 [0.86, 0.94]* | 0.86 [0.81, 0.91]* | 1.17 [1.10, 1.25]* | - |
| mimo-rl-2508 | single | ADE objects with a count, with frequency | 13515 (1836) | 1.07 [0.99, 1.15] | 0.96 [0.92, 1.00]* | 0.98 [0.94, 1.02] | 1.24 [1.15, 1.32]* | - |
| qwen3vl-8b-instruct | default | all objects | 25815 (3608) | 1.08 [1.01, 1.15]* | 0.94 [0.91, 0.97]* | 0.96 [0.93, 1.00]* | - | - |
| qwen3vl-8b-instruct | default | objects with a count, with frequency | 25815 (3608) | 1.04 [0.97, 1.11] | 0.94 [0.91, 0.97]* | 0.95 [0.92, 0.99]* | 1.32 [1.25, 1.40]* | - |
| qwen3vl-8b-instruct | default | objects with a count except person, with frequency | 21125 (3486) | 1.07 [1.00, 1.14]* | 0.95 [0.91, 0.98]* | 0.99 [0.95, 1.02] | 0.92 [0.87, 0.98]* | - |
| qwen3vl-8b-instruct | default | COCO objects, with frequency | 12300 (1772) | 0.93 [0.85, 1.02] | 0.89 [0.84, 0.93]* | 0.94 [0.89, 0.99]* | 1.61 [1.49, 1.75]* | - |
| qwen3vl-8b-instruct | default | ADE objects with a count, with frequency | 13515 (1836) | 1.13 [1.04, 1.24]* | 0.98 [0.94, 1.02] | 0.95 [0.90, 0.99]* | 1.16 [1.07, 1.25]* | - |
| qwen3vl-8b-instruct | default | all objects, with single-object correctness | 25815 (3608) | 1.05 [0.97, 1.14] | 0.95 [0.90, 0.99]* | 0.91 [0.86, 0.96]* | - | 78.39 [69.41, 88.54]* |
| qwen3vl-8b-instruct | single | all objects | 25815 (3608) | 1.08 [1.02, 1.15]* | 0.95 [0.92, 0.99]* | 1.00 [0.96, 1.04] | - | - |
| qwen3vl-8b-instruct | single | objects with a count, with frequency | 25815 (3608) | 1.05 [0.98, 1.12] | 0.95 [0.92, 0.99]* | 0.99 [0.95, 1.03] | 1.27 [1.20, 1.35]* | - |
| qwen3vl-8b-instruct | single | objects with a count except person, with frequency | 21125 (3486) | 1.09 [1.02, 1.16]* | 0.96 [0.93, 0.99]* | 1.01 [0.97, 1.05] | 0.96 [0.90, 1.01] | - |
| qwen3vl-8b-instruct | single | COCO objects, with frequency | 12300 (1772) | 0.91 [0.83, 0.99]* | 0.88 [0.83, 0.93]* | 0.98 [0.93, 1.05] | 1.43 [1.33, 1.54]* | - |
| qwen3vl-8b-instruct | single | ADE objects with a count, with frequency | 13515 (1836) | 1.17 [1.08, 1.28]* | 1.01 [0.96, 1.05] | 0.98 [0.93, 1.03] | 1.18 [1.09, 1.27]* | - |
| qwen3vl-8b-thinking | default | all objects | 25815 (3608) | 0.98 [0.93, 1.03] | 0.93 [0.91, 0.95]* | 0.95 [0.92, 0.97]* | - | - |
| qwen3vl-8b-thinking | default | objects with a count, with frequency | 25815 (3608) | 0.94 [0.90, 0.99]* | 0.93 [0.90, 0.95]* | 0.93 [0.91, 0.96]* | 1.36 [1.29, 1.43]* | - |
| qwen3vl-8b-thinking | default | objects with a count except person, with frequency | 21125 (3486) | 0.98 [0.93, 1.03] | 0.93 [0.91, 0.96]* | 0.96 [0.93, 0.99]* | 0.98 [0.93, 1.03] | - |
| qwen3vl-8b-thinking | default | COCO objects, with frequency | 12300 (1772) | 0.88 [0.82, 0.94]* | 0.90 [0.87, 0.94]* | 0.92 [0.88, 0.96]* | 1.57 [1.47, 1.68]* | - |
| qwen3vl-8b-thinking | default | ADE objects with a count, with frequency | 13515 (1836) | 1.00 [0.93, 1.07] | 0.95 [0.91, 0.98]* | 0.93 [0.90, 0.97]* | 1.22 [1.14, 1.31]* | - |
| qwen3vl-8b-thinking | default | all objects, with single-object correctness | 25815 (3608) | 0.94 [0.89, 0.99]* | 0.94 [0.92, 0.97]* | 0.92 [0.89, 0.95]* | - | 15.44 [14.07, 16.94]* |
| qwen3vl-8b-thinking | single | all objects | 25815 (3608) | 1.06 [1.00, 1.12]* | 0.94 [0.91, 0.97]* | 0.99 [0.96, 1.03] | - | - |
| qwen3vl-8b-thinking | single | objects with a count, with frequency | 25815 (3608) | 1.02 [0.96, 1.08] | 0.94 [0.91, 0.97]* | 0.98 [0.95, 1.01] | 1.35 [1.29, 1.43]* | - |
| qwen3vl-8b-thinking | single | objects with a count except person, with frequency | 21125 (3486) | 1.06 [1.00, 1.12] | 0.95 [0.92, 0.98]* | 1.01 [0.98, 1.05] | 0.97 [0.92, 1.02] | - |
| qwen3vl-8b-thinking | single | COCO objects, with frequency | 12300 (1772) | 0.92 [0.85, 1.01] | 0.91 [0.86, 0.95]* | 0.95 [0.90, 1.01] | 1.51 [1.40, 1.62]* | - |
| qwen3vl-8b-thinking | single | ADE objects with a count, with frequency | 13515 (1836) | 1.10 [1.02, 1.19]* | 0.96 [0.92, 1.00] | 0.98 [0.94, 1.03] | 1.25 [1.17, 1.34]* | - |

## (b) B labelled A (uncut B boxes)

| model | probe | sample | n (groups) | size (log) | area rank | centre distance | correct alone | A-B similarity | B-A gap |
|---|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | default | B boxes | 973 (499) | 0.93 [0.71, 1.22] | 1.03 [0.87, 1.21] | 0.97 [0.81, 1.17] | - | 0.95 [0.78, 1.16] | 0.66 [0.53, 0.83]* |
| mimo-sft-2508 | default | B boxes, with single-object correctness | 973 (499) | 0.91 [0.69, 1.20] | 0.99 [0.84, 1.17] | 0.93 [0.77, 1.13] | 0.32 [0.22, 0.45]* | 0.94 [0.77, 1.14] | 0.67 [0.54, 0.84]* |
| mimo-sft-2508 | single | B boxes | 987 (498) | 1.02 [0.75, 1.39] | 0.92 [0.75, 1.12] | 1.06 [0.85, 1.32] | - | 1.15 [0.91, 1.45] | 0.66 [0.48, 0.90]* |
| mimo-rl-2508 | default | B boxes | 926 (492) | 0.72 [0.55, 0.94]* | 0.94 [0.80, 1.10] | 0.92 [0.77, 1.11] | - | 0.88 [0.72, 1.09] | 0.63 [0.49, 0.81]* |
| mimo-rl-2508 | default | B boxes, with single-object correctness | 926 (492) | 0.69 [0.52, 0.91]* | 0.90 [0.75, 1.08] | 0.89 [0.73, 1.09] | 0.18 [0.12, 0.27]* | 0.87 [0.70, 1.08] | 0.64 [0.50, 0.82]* |
| mimo-rl-2508 | single | B boxes | 987 (497) | 1.09 [0.81, 1.46] | 1.09 [0.90, 1.33] | 0.93 [0.75, 1.16] | - | 1.08 [0.86, 1.36] | 0.60 [0.41, 0.87]* |
| qwen3vl-8b-instruct | default | B boxes | 1004 (502) | 0.86 [0.67, 1.11] | 1.12 [0.96, 1.32] | 1.06 [0.87, 1.29] | - | 0.89 [0.72, 1.10] | 0.50 [0.38, 0.67]* |
| qwen3vl-8b-instruct | default | B boxes, with single-object correctness | 1004 (502) | 1.03 [0.79, 1.34] | 1.20 [1.00, 1.43]* | 1.11 [0.90, 1.37] | 0.12 [0.08, 0.19]* | 0.88 [0.72, 1.08] | 0.52 [0.38, 0.72]* |
| qwen3vl-8b-instruct | single | B boxes | 1004 (502) | 0.82 [0.59, 1.15] | 1.08 [0.90, 1.28] | 0.98 [0.79, 1.22] | - | 1.17 [0.93, 1.46] | 0.60 [0.43, 0.84]* |
| qwen3vl-8b-thinking | default | B boxes | 911 (483) | 0.83 [0.62, 1.11] | 1.04 [0.89, 1.21] | 1.19 [0.98, 1.44] | - | 0.91 [0.74, 1.11] | 0.69 [0.57, 0.84]* |
| qwen3vl-8b-thinking | default | B boxes, with single-object correctness | 911 (483) | 0.95 [0.72, 1.24] | 1.03 [0.88, 1.21] | 1.23 [1.01, 1.50]* | 0.16 [0.10, 0.25]* | 0.93 [0.76, 1.13] | 0.69 [0.56, 0.85]* |
| qwen3vl-8b-thinking | single | B boxes | 987 (499) | 0.83 [0.61, 1.12] | 1.08 [0.92, 1.28] | 0.99 [0.81, 1.22] | - | 0.98 [0.78, 1.24] | 0.72 [0.54, 0.97]* |

`*`: p < 0.05 (Wald, cluster-robust; not adjusted for multiple fits).

## Strict parse (robustness)

The same fits with correctness and B=A read from ROPE's official (strict) parser instead of the tolerant one. Truncated objects are wrong and truncated B boxes are left out, as above. The figures use the tolerant parse only.

## (c) Correct, strict parse

| model | probe | sample | n (groups) | size (log) | area rank | centre distance | frequency (log) | correct alone |
|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | default | all objects | 25815 (3608) | 1.01 [0.96, 1.06] | 0.93 [0.91, 0.96]* | 0.95 [0.92, 0.98]* | - | - |
| mimo-sft-2508 | default | objects with a count, with frequency | 25815 (3608) | 0.97 [0.92, 1.02] | 0.93 [0.91, 0.96]* | 0.94 [0.91, 0.97]* | 1.32 [1.26, 1.38]* | - |
| mimo-sft-2508 | default | objects with a count except person, with frequency | 21125 (3486) | 1.02 [0.96, 1.08] | 0.95 [0.92, 0.97]* | 0.96 [0.93, 0.99]* | 0.95 [0.91, 1.00]* | - |
| mimo-sft-2508 | default | COCO objects, with frequency | 12300 (1772) | 0.95 [0.88, 1.02] | 0.93 [0.90, 0.97]* | 0.89 [0.85, 0.94]* | 1.46 [1.37, 1.56]* | - |
| mimo-sft-2508 | default | ADE objects with a count, with frequency | 13515 (1836) | 1.00 [0.93, 1.07] | 0.93 [0.90, 0.97]* | 0.96 [0.92, 1.00]* | 1.23 [1.15, 1.30]* | - |
| mimo-sft-2508 | default | all objects, with single-object correctness | 25815 (3608) | 1.02 [0.97, 1.07] | 0.97 [0.94, 0.99]* | 0.95 [0.92, 0.98]* | - | 9.70 [8.93, 10.54]* |
| mimo-sft-2508 | single | all objects | 25815 (3608) | 1.00 [0.94, 1.06] | 0.92 [0.89, 0.94]* | 0.97 [0.93, 1.00]* | - | - |
| mimo-sft-2508 | single | objects with a count, with frequency | 25815 (3608) | 0.99 [0.93, 1.04] | 0.92 [0.89, 0.94]* | 0.96 [0.93, 0.99]* | 1.09 [1.05, 1.14]* | - |
| mimo-sft-2508 | single | objects with a count except person, with frequency | 21125 (3486) | 1.02 [0.96, 1.08] | 0.92 [0.89, 0.95]* | 0.98 [0.95, 1.02] | 0.92 [0.87, 0.96]* | - |
| mimo-sft-2508 | single | COCO objects, with frequency | 12300 (1772) | 0.90 [0.83, 0.98]* | 0.88 [0.84, 0.93]* | 0.95 [0.90, 1.00] | 0.97 [0.91, 1.03] | - |
| mimo-sft-2508 | single | ADE objects with a count, with frequency | 13515 (1836) | 1.07 [0.99, 1.15] | 0.95 [0.91, 0.98]* | 0.96 [0.92, 1.00] | 1.18 [1.11, 1.25]* | - |
| mimo-rl-2508 | default | all objects | 25815 (3608) | 1.02 [0.97, 1.07] | 0.95 [0.93, 0.98]* | 0.96 [0.93, 0.98]* | - | - |
| mimo-rl-2508 | default | objects with a count, with frequency | 25815 (3608) | 0.98 [0.94, 1.03] | 0.95 [0.93, 0.98]* | 0.94 [0.92, 0.97]* | 1.32 [1.27, 1.38]* | - |
| mimo-rl-2508 | default | objects with a count except person, with frequency | 21125 (3486) | 1.02 [0.97, 1.07] | 0.96 [0.94, 0.99]* | 0.98 [0.95, 1.00] | 1.00 [0.95, 1.04] | - |
| mimo-rl-2508 | default | COCO objects, with frequency | 12300 (1772) | 0.93 [0.87, 0.99]* | 0.94 [0.90, 0.97]* | 0.91 [0.87, 0.94]* | 1.42 [1.34, 1.52]* | - |
| mimo-rl-2508 | default | ADE objects with a count, with frequency | 13515 (1836) | 1.03 [0.96, 1.10] | 0.96 [0.93, 1.00]* | 0.97 [0.93, 1.00] | 1.24 [1.17, 1.32]* | - |
| mimo-rl-2508 | default | all objects, with single-object correctness | 25815 (3608) | 1.05 [1.00, 1.10]* | 0.99 [0.96, 1.01] | 0.97 [0.94, 0.99]* | - | 4.35 [4.07, 4.65]* |
| mimo-rl-2508 | single | all objects | 25815 (3608) | 0.94 [0.90, 0.99]* | 0.90 [0.88, 0.92]* | 0.95 [0.93, 0.98]* | - | - |
| mimo-rl-2508 | single | objects with a count, with frequency | 25815 (3608) | 0.93 [0.88, 0.97]* | 0.90 [0.88, 0.92]* | 0.95 [0.92, 0.98]* | 1.16 [1.12, 1.22]* | - |
| mimo-rl-2508 | single | objects with a count except person, with frequency | 21125 (3486) | 0.97 [0.92, 1.02] | 0.91 [0.88, 0.93]* | 0.99 [0.96, 1.02] | 0.92 [0.88, 0.96]* | - |
| mimo-rl-2508 | single | COCO objects, with frequency | 12300 (1772) | 0.90 [0.84, 0.97]* | 0.90 [0.87, 0.94]* | 0.89 [0.85, 0.94]* | 1.09 [1.03, 1.16]* | - |
| mimo-rl-2508 | single | ADE objects with a count, with frequency | 13515 (1836) | 0.96 [0.89, 1.02] | 0.90 [0.87, 0.94]* | 0.99 [0.95, 1.03] | 1.23 [1.16, 1.31]* | - |
| qwen3vl-8b-instruct | default | all objects | 25815 (3608) | 1.07 [1.00, 1.14]* | 0.94 [0.91, 0.97]* | 0.96 [0.93, 1.00]* | - | - |
| qwen3vl-8b-instruct | default | objects with a count, with frequency | 25815 (3608) | 1.03 [0.97, 1.10] | 0.94 [0.91, 0.97]* | 0.95 [0.92, 0.99]* | 1.32 [1.24, 1.39]* | - |
| qwen3vl-8b-instruct | default | objects with a count except person, with frequency | 21125 (3486) | 1.06 [0.99, 1.12] | 0.94 [0.91, 0.97]* | 0.99 [0.95, 1.02] | 0.92 [0.87, 0.98]* | - |
| qwen3vl-8b-instruct | default | COCO objects, with frequency | 12300 (1772) | 0.94 [0.86, 1.03] | 0.89 [0.84, 0.94]* | 0.94 [0.89, 1.00]* | 1.61 [1.49, 1.74]* | - |
| qwen3vl-8b-instruct | default | ADE objects with a count, with frequency | 13515 (1836) | 1.12 [1.02, 1.21]* | 0.97 [0.93, 1.02] | 0.95 [0.90, 0.99]* | 1.15 [1.06, 1.24]* | - |
| qwen3vl-8b-instruct | default | all objects, with single-object correctness | 25815 (3608) | 1.03 [0.95, 1.11] | 0.94 [0.90, 0.98]* | 0.91 [0.87, 0.96]* | - | 72.55 [64.21, 81.97]* |
| qwen3vl-8b-instruct | single | all objects | 25815 (3608) | 1.08 [1.02, 1.15]* | 0.95 [0.92, 0.99]* | 1.00 [0.96, 1.04] | - | - |
| qwen3vl-8b-instruct | single | objects with a count, with frequency | 25815 (3608) | 1.05 [0.98, 1.12] | 0.95 [0.92, 0.99]* | 0.99 [0.95, 1.03] | 1.27 [1.20, 1.35]* | - |
| qwen3vl-8b-instruct | single | objects with a count except person, with frequency | 21125 (3486) | 1.09 [1.02, 1.16]* | 0.96 [0.93, 0.99]* | 1.01 [0.97, 1.05] | 0.96 [0.90, 1.01] | - |
| qwen3vl-8b-instruct | single | COCO objects, with frequency | 12300 (1772) | 0.91 [0.83, 0.99]* | 0.88 [0.83, 0.93]* | 0.98 [0.93, 1.05] | 1.43 [1.33, 1.54]* | - |
| qwen3vl-8b-instruct | single | ADE objects with a count, with frequency | 13515 (1836) | 1.17 [1.08, 1.28]* | 1.01 [0.96, 1.05] | 0.98 [0.93, 1.03] | 1.18 [1.09, 1.27]* | - |
| qwen3vl-8b-thinking | default | all objects | 25815 (3608) | 0.98 [0.93, 1.03] | 0.93 [0.91, 0.95]* | 0.95 [0.92, 0.97]* | - | - |
| qwen3vl-8b-thinking | default | objects with a count, with frequency | 25815 (3608) | 0.94 [0.90, 0.99]* | 0.93 [0.90, 0.95]* | 0.93 [0.91, 0.96]* | 1.36 [1.29, 1.43]* | - |
| qwen3vl-8b-thinking | default | objects with a count except person, with frequency | 21125 (3486) | 0.98 [0.93, 1.03] | 0.94 [0.91, 0.96]* | 0.96 [0.93, 0.99]* | 0.98 [0.93, 1.03] | - |
| qwen3vl-8b-thinking | default | COCO objects, with frequency | 12300 (1772) | 0.88 [0.82, 0.94]* | 0.90 [0.87, 0.94]* | 0.92 [0.88, 0.96]* | 1.57 [1.47, 1.68]* | - |
| qwen3vl-8b-thinking | default | ADE objects with a count, with frequency | 13515 (1836) | 1.00 [0.93, 1.07] | 0.95 [0.91, 0.98]* | 0.93 [0.90, 0.97]* | 1.22 [1.14, 1.31]* | - |
| qwen3vl-8b-thinking | default | all objects, with single-object correctness | 25815 (3608) | 0.94 [0.89, 0.99]* | 0.94 [0.92, 0.97]* | 0.92 [0.89, 0.95]* | - | 15.40 [14.04, 16.90]* |
| qwen3vl-8b-thinking | single | all objects | 25815 (3608) | 1.06 [1.00, 1.12]* | 0.94 [0.91, 0.97]* | 0.99 [0.96, 1.03] | - | - |
| qwen3vl-8b-thinking | single | objects with a count, with frequency | 25815 (3608) | 1.02 [0.96, 1.08] | 0.94 [0.91, 0.97]* | 0.98 [0.95, 1.01] | 1.35 [1.29, 1.43]* | - |
| qwen3vl-8b-thinking | single | objects with a count except person, with frequency | 21125 (3486) | 1.06 [1.00, 1.12] | 0.95 [0.92, 0.98]* | 1.01 [0.98, 1.05] | 0.97 [0.92, 1.02] | - |
| qwen3vl-8b-thinking | single | COCO objects, with frequency | 12300 (1772) | 0.92 [0.85, 1.01] | 0.91 [0.86, 0.95]* | 0.95 [0.90, 1.01] | 1.51 [1.40, 1.62]* | - |
| qwen3vl-8b-thinking | single | ADE objects with a count, with frequency | 13515 (1836) | 1.10 [1.02, 1.19]* | 0.96 [0.92, 1.00] | 0.98 [0.94, 1.03] | 1.25 [1.17, 1.34]* | - |

## (d) B labelled A (uncut B boxes), strict parse

| model | probe | sample | n (groups) | size (log) | area rank | centre distance | correct alone | A-B similarity | B-A gap |
|---|---|---|---|---|---|---|---|---|---|
| mimo-sft-2508 | default | B boxes | 973 (499) | 0.93 [0.71, 1.22] | 1.03 [0.88, 1.21] | 0.98 [0.81, 1.17] | - | 0.95 [0.78, 1.15] | 0.67 [0.53, 0.83]* |
| mimo-sft-2508 | default | B boxes, with single-object correctness | 973 (499) | 0.91 [0.69, 1.20] | 0.99 [0.84, 1.17] | 0.93 [0.77, 1.13] | 0.31 [0.22, 0.44]* | 0.93 [0.77, 1.13] | 0.68 [0.55, 0.85]* |
| mimo-sft-2508 | single | B boxes | 987 (498) | 1.04 [0.76, 1.42] | 0.94 [0.77, 1.14] | 1.07 [0.86, 1.33] | - | 1.16 [0.92, 1.46] | 0.66 [0.48, 0.90]* |
| mimo-rl-2508 | default | B boxes | 926 (492) | 0.77 [0.58, 1.02] | 1.01 [0.85, 1.19] | 1.00 [0.83, 1.20] | - | 0.95 [0.77, 1.17] | 0.57 [0.44, 0.74]* |
| mimo-rl-2508 | default | B boxes, with single-object correctness | 926 (492) | 0.77 [0.58, 1.00] | 1.00 [0.84, 1.18] | 0.99 [0.82, 1.20] | 0.28 [0.19, 0.42]* | 0.93 [0.76, 1.14] | 0.59 [0.46, 0.75]* |
| mimo-rl-2508 | single | B boxes | 987 (497) | 0.74 [0.49, 1.12] | 1.07 [0.85, 1.34] | 1.01 [0.79, 1.29] | - | 1.01 [0.76, 1.36] | 0.38 [0.26, 0.55]* |
| qwen3vl-8b-instruct | default | B boxes | 1004 (502) | 0.86 [0.67, 1.11] | 1.12 [0.96, 1.32] | 1.06 [0.87, 1.29] | - | 0.89 [0.72, 1.10] | 0.50 [0.38, 0.67]* |
| qwen3vl-8b-instruct | default | B boxes, with single-object correctness | 1004 (502) | 1.03 [0.79, 1.34] | 1.20 [1.00, 1.43]* | 1.11 [0.90, 1.37] | 0.12 [0.08, 0.19]* | 0.88 [0.72, 1.08] | 0.52 [0.38, 0.72]* |
| qwen3vl-8b-instruct | single | B boxes | 1004 (502) | 0.82 [0.59, 1.15] | 1.08 [0.90, 1.28] | 0.98 [0.79, 1.22] | - | 1.17 [0.93, 1.46] | 0.60 [0.43, 0.84]* |
| qwen3vl-8b-thinking | default | B boxes | 911 (483) | 0.83 [0.62, 1.11] | 1.04 [0.89, 1.21] | 1.19 [0.98, 1.44] | - | 0.91 [0.74, 1.11] | 0.69 [0.57, 0.84]* |
| qwen3vl-8b-thinking | default | B boxes, with single-object correctness | 911 (483) | 0.95 [0.72, 1.24] | 1.03 [0.88, 1.21] | 1.23 [1.01, 1.50]* | 0.16 [0.10, 0.25]* | 0.93 [0.76, 1.13] | 0.69 [0.56, 0.85]* |
| qwen3vl-8b-thinking | single | B boxes | 987 (499) | 0.83 [0.61, 1.12] | 1.08 [0.92, 1.28] | 0.99 [0.81, 1.22] | - | 0.98 [0.78, 1.24] | 0.72 [0.54, 0.97]* |

`*`: p < 0.05 (Wald, cluster-robust; not adjusted for multiple fits).

