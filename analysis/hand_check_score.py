"""Score the think-answer hand check (RQ2, Table 2): how often the automatic trace reading of
analysis/think_answer.py matches the hand reading (read-only).

The 150 items are a sample stratified by model and automatic group, with rare groups
over-represented, so the raw agreement is reported per stratum and the overall accuracy is
weighted by each stratum's share of the B objects it stands for (cut calls excluded, as in the
sample). CI: 95% percentile bootstrap, resampling items within each stratum (2,000 reps).

Usage:
  python analysis/hand_check_score.py VERDICTS.csv THINK_ANSWER_ROWS.jsonl > hand_check_score.md
VERDICTS.csv is the hand-check page's export (columns item, key, model, auto_group, auto, hand,
hand_none, agree, note); THINK_ANSWER_ROWS.jsonl comes from think_answer.py --out-dir.
"""
import csv
import json
import sys
from collections import Counter, defaultdict

import numpy as np

NAMES = {"mimo-sft-2508": "MiMo-VL-7B-SFT", "mimo-rl-2508": "MiMo-VL-7B-RL", "qwen3vl-8b-thinking": "Qwen3-VL-8B-Thinking"}


def main():
    verdicts = [r for r in csv.DictReader(open(sys.argv[1]))]
    pop = Counter()
    for line in open(sys.argv[2]):
        r = json.loads(line)
        if not r["cut"]:
            pop[(r["model"], r["group"])] += 1
    strata = defaultdict(list)
    for v in verdicts:
        strata[(v["model"], v["auto_group"])].append(v["agree"].strip().lower() == "true")
    print("# Think-answer hand check: accuracy of the automatic reading\n")
    print(f"{len(verdicts)} items checked by hand. Raw agreement per stratum; 'weighted' weights each stratum by its "
          "share of the uncut B objects of that model (or of all three models).\n")
    print("| model | automatic group | B objects in data | checked | agree | % |")
    print("|---|---|---|---|---|---|")
    for (m, g) in sorted(pop, key=lambda k: (list(NAMES).index(k[0]) if k[0] in NAMES else 9, k[1])):
        xs = strata.get((m, g), [])
        print(f"| {NAMES.get(m, m)} | {g} | {pop[(m, g)]} | {len(xs)} | {sum(xs)} | "
              f"{100 * sum(xs) / len(xs):.0f} |" if xs else f"| {NAMES.get(m, m)} | {g} | {pop[(m, g)]} | 0 | – | – |")
    rng = np.random.default_rng(0)

    def weighted(keys):
        keys = [k for k in keys if strata.get(k)]
        w = np.array([pop[k] for k in keys], float)
        w /= w.sum()
        point = sum(wi * np.mean(strata[k]) for wi, k in zip(w, keys))
        reps = [sum(wi * np.mean(rng.choice(strata[k], len(strata[k]))) for wi, k in zip(w, keys)) for _ in range(2000)]
        return 100 * point, 100 * np.percentile(reps, 2.5), 100 * np.percentile(reps, 97.5), sum(len(strata[k]) for k in keys)

    print("\n| scope | checked | raw agreement % | weighted accuracy % [95% CI] |")
    print("|---|---|---|---|")
    for m in NAMES:
        keys = [k for k in pop if k[0] == m]
        raw = [x for k in keys for x in strata.get(k, [])]
        if raw:
            p, lo, hi, n = weighted(keys)
            print(f"| {NAMES[m]} | {n} | {100 * np.mean(raw):.1f} | {p:.1f} [{lo:.1f}, {hi:.1f}] |")
    raw = [x for xs in strata.values() for x in xs]
    if raw:
        p, lo, hi, n = weighted(list(pop))
        print(f"| all three models | {n} | {100 * np.mean(raw):.1f} | {p:.1f} [{lo:.1f}, {hi:.1f}] |")
    notes = [v for v in verdicts if v.get("note", "").strip()]
    if notes:
        print("\n## Notes left during the check\n")
        for v in notes:
            print(f"- item {v['item']} ({NAMES.get(v['model'], v['model'])}, auto {v['auto'] or 'none'}, hand "
                  f"{'none' if v['hand_none'].lower() == 'true' else v['hand']}): {v['note']}")


if __name__ == "__main__":
    main()
