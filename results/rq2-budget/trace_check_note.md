# Check of the trace-reading rule (Table 2 of the budget section), 2026-12-04

This is the check that `results/rq2-budget/README.md` lists as missing. **It was not done by a person.**
The 150 traces were read by an AI model (Claude Opus 5.5), not by a team member, so the report must not
call it a hand check unless a team member also reads the items.

## What was done

- `analysis/think_answer.py --out-dir DIR --sample 150` was rerun on the six RQ1 Adversarial default
  files of the three thinking models (branches `rq1/mimo-sft-2508`, `rq2/forcing-results`,
  `rq1/qwen3vl-8b-thinking`). The sample it wrote is identical to the committed
  `hand_check_sample.csv`.
- Three readers each read 50 traces. A reader saw only the item number, the number of the B box, the
  50 candidate classes and the trace. It did not see the automatic reading, the group, the gold class,
  the class of A or the model's answer. It wrote the candidate class that the trace finally gives B,
  or `none`.
- The readings were joined with the automatic readings and scored with `analysis/hand_check_score.py`.
- 22 of the 77 items where the two readings differ were read a second time (all 9 of "trace right,
  answer wrong", 8 of "trace wrong, answer right", 5 of "never names", including the two items a reader
  had marked unsure). The second reading agreed with the first reader in all 22.

Files: `trace_check_verdicts.csv` (the format `hand_check_score.py` reads) and
`trace_check_readings.jsonl` (the raw readings with the readers' notes).

## Result

| automatic group | B objects in the data (SFT / RL / Qwen-Thinking) | read | reading = automatic |
|---|---|---|---|
| trace right | 446 / 438 / 419 | 37 | 37 |
| trace wrong, answer wrong | 505 / 441 / 431 | 36 | 36 |
| trace wrong, answer right | 8 / 32 / 31 | 32 | 0 |
| trace right, answer wrong | 2 / 3 / 4 | 9 (all of them) | 0 |
| never names | 12 / 12 / 26 | 36 | 0 |

Weighted by each group's share of the uncut B objects, the rule is right for 97.7% (MiMo-SFT), 94.9%
(MiMo-RL) and 93.3% (Qwen-Thinking) of B objects, 95.4% over the three models. The script prints the
interval [95.4, 95.4]; that is not a real interval, because agreement is 0% or 100% inside every group
and the bootstrap then has nothing to vary.

**In all 150 items the class the reader took from the trace equals the model's final answer for B.**
The readers did not see the answers.

## What this means for Table 2

1. The rule is right where the trace and the answer agree, and wrong in every item read from the three
   small groups. Those three groups are the cases the table is about.
2. "Trace right, answer wrong" (0.2 to 0.4% of B objects, 9 objects in all): all 9 were read. In each
   the trace ends on the same wrong class as the answer. No object was found whose answer departs
   from the trace's final class.
3. "Trace wrong, answer right" (the answer corrects the trace): in all 32 read, the trace names B
   correctly and the rule picked up the class of A from nearby text.
4. "Never names": in 35 of 36 the trace gives one class to all five boxes together ("all five are
   person"), and in one (item 117) it names obj5 in a bullet line that the rule drops.
5. The sentence "the answer follows the reasoning" is supported more strongly than the table says: 150
   of 150. The counts in the three small groups, and the count of B=A answers whose trace ends on B
   (1 to 3 per model), should not be reported as findings. The "revised A to B / B to A" columns use
   the same rule for the first and last reading and were not checked.

## Why the rule misreads (checked with `think_answer.mentions` on the items named)

- The window takes the last candidate class up to the end of the line, so a description after the
  label wins: "obj5: column (the vertical structure on the building)" is read as building (item 2;
  also 14, 23, 86, 124, 126).
- The word "box" in "red box" is read as the class `box` when `box` is a candidate (item 24; five
  more differing items have the automatic reading `box`: 30, 87, 106, 127, 141).
- A mention of B inside the line of another box counts as a statement about B: "obj2: the box above
  obj1, that's a clock" gives obj1 the class clock (item 147).
- A bullet dash before the mention ("- obj5: ...") is treated as a range such as "obj1 - obj5" and the
  mention is dropped (item 117).
- Statements about all five boxes are left out by design.

## Limits

- Every reading is by an AI model. No person has read the traces.
- The two large groups were sampled at 12 or 13 items per model (73 in all, 73 agree).
- Items 112 and 146: the trace never names obj1 on its own and says all boxes are people; the reader
  took person and marked both unsure.
