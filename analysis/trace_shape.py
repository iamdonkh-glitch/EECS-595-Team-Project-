"""RQ2 finer directions 1 and 3 on the RQ1 default runs of the thinking models (read-only).

1. Natural thinking length vs correctness at the 8,192-token cap: B accuracy and B = A on
   Adversarial, and per-object accuracy on Heterogeneous, by thinking-length quintile (quintiles
   per model over its uncut calls); cut calls form their own bin. Harder images may also draw
   longer traces, so this is a correlation; the budget sweep is the manipulation.
2. Where B gets its label and whether the trace walks the boxes in order (Adversarial, uncut):
   - order: the first mentions of boxes 1-5 appear in the order 1, 2, 3, 4, 5;
   - B's first and final readings as a share of the trace length (0 = start, 1 = end);
   - in AAAAB, whether B (box 5) is first read after all four A boxes were mentioned;
   - B = A among traces that walk the boxes in order vs not.
Mentions and readings follow analysis/think_answer.py.

Usage: python analysis/trace_shape.py RQ1_DEFAULT_FILES... > DIR/trace_shape.md
"""
import json
import os
import sys
from collections import defaultdict

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from think_answer import mentions, read_b, candidates  # noqa: E402

NAMES = {"mimo-sft-2508": "MiMo-VL-7B-SFT", "mimo-rl-2508": "MiMo-VL-7B-RL", "qwen3vl-8b-thinking": "Qwen3-VL-8B-Thinking"}
SPLITS = {"train": "Seen", "validation": "Unseen"}


def rows(paths):
    for p in paths:
        for line in open(p):
            r = json.loads(line)
            if r["probe"] == "default" and r["subset"] in ("AAAAB", "BAAAA", "heterogenous"):
                yield r


def pct(a, n):
    return f"{100 * a / n:.1f}" if n else "–"


def length_table(rs):
    by_model = defaultdict(list)
    for r in rs:
        by_model[r["model"]].append(r)
    print("## 1. Natural thinking length vs correctness (RQ1 runs, 8,192-token cap)\n")
    print("Quintiles of thinking tokens per model over uncut calls (Adversarial and Heterogeneous together); "
          "cut calls are their own bin and are wrong. B = A: B answered with the A class.\n")
    print("| model | thinking tokens | Adv. images | B accuracy % | B = A % | Het. images | Het. per-object acc. % |")
    print("|---|---|---|---|---|---|---|")
    for m in NAMES:
        rr = by_model.get(m, [])
        if not rr:
            continue
        uncut = [r for r in rr if r["finish_reason"][0] != "length"]
        edges = np.quantile([r["thinking_tokens"][0] for r in uncut], [0, .2, .4, .6, .8, 1])
        bins = [(f"{int(edges[i])}–{int(edges[i + 1])}", lambda t, i=i: (edges[i] <= t <= edges[i + 1]) if i == 0 else (edges[i] < t <= edges[i + 1]))
                for i in range(5)]
        groups = [(lab, [r for r in uncut if f(r["thinking_tokens"][0])]) for lab, f in bins]
        groups.append(("cut at 8,192", [r for r in rr if r["finish_reason"][0] == "length"]))
        for lab, g in groups:
            adv = [r for r in g if r["subset"] != "heterogenous"]
            het = [r for r in g if r["subset"] == "heterogenous"]
            ok = ba = 0
            for r in adv:
                k = 5 if r["subset"] == "AAAAB" else 1
                pos = r["obj_indices"].index(k)
                a_cls = r["all_gold_labels"][1 if k == 1 else 0]
                cut = r["finish_reason"][0] == "length"
                ok += bool(r["tolerant_correct_flags"][pos]) and not cut
                ba += (not cut) and r["tolerant_labels"][pos] == a_cls
            hok = sum(sum(bool(f) and r["finish_reason"][0] != "length" for f in r["tolerant_correct_flags"]) for r in het)
            print(f"| {NAMES[m]} | {lab} | {len(adv)} | {pct(ok, len(adv))} | {pct(ba, len(adv))} | {len(het)} | {pct(hok, 5 * len(het))} |")
    print()


def first_positions(trace):
    firsts = {}
    for k in range(1, 6):
        ms = mentions(trace, k)
        if ms:
            firsts[k] = ms[0][0]
    return firsts


def shape_table(rs):
    print("## 2. Where B gets its label, and box order (RQ1 runs, Adversarial, uncut calls)\n")
    print("In order = the first mentions of boxes 1–5 all appear, in the order 1, 2, 3, 4, 5. Positions are shares of "
          "the trace length (median). 'B after A boxes' (AAAAB only) = box 5's first reading comes after all four A boxes were mentioned.\n")
    print("| model | order | n | all 5 boxes mentioned % | in order % | B first reading, position | B final reading, position | B after A boxes % | B = A, in order | B = A, not in order |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    cells = defaultdict(list)
    for r in rs:
        if r["subset"] == "heterogenous" or r["finish_reason"][0] == "length":
            continue
        cells[(r["model"], r["subset"])].append(r)
    for m in NAMES:
        for sub in ("AAAAB", "BAAAA"):
            rr = cells.get((m, sub), [])
            if not rr:
                continue
            k = 5 if sub == "AAAAB" else 1
            n_all5 = n_order = n_after = n_after_den = 0
            pos_first, pos_final = [], []
            ba_in, n_in, ba_out, n_out = 0, 0, 0, 0
            for r in rr:
                tr = r["trace_text"][0] or ""
                L = max(len(tr), 1)
                firsts = first_positions(tr)
                all5 = len(firsts) == 5
                in_order = all5 and [firsts[j] for j in range(1, 6)] == sorted(firsts.values())
                n_all5 += all5
                n_order += in_order
                cands = candidates(r["split"], r["data_source"])
                _, _, _, readings = read_b(tr, k, cands)
                if readings:
                    first_off = tr.find(readings[0][1])
                    last_off = tr.rfind(readings[-1][1])
                    pos_first.append(first_off / L)
                    pos_final.append(last_off / L)
                    if sub == "AAAAB" and all(j in firsts for j in range(1, 5)):
                        n_after_den += 1
                        n_after += first_off > max(firsts[j] for j in range(1, 5))
                pos = r["obj_indices"].index(k)
                is_a = r["tolerant_labels"][pos] == r["all_gold_labels"][1 if k == 1 else 0]
                if in_order:
                    n_in += 1; ba_in += is_a
                else:
                    n_out += 1; ba_out += is_a
            med = lambda v: f"{np.median(v):.2f}" if v else "–"
            print(f"| {NAMES[m]} | {sub} | {len(rr)} | {pct(n_all5, len(rr))} | {pct(n_order, len(rr))} | {med(pos_first)} | "
                  f"{med(pos_final)} | {pct(n_after, n_after_den) if sub == 'AAAAB' else '–'} | "
                  f"{pct(ba_in, n_in)}% (n={n_in}) | {pct(ba_out, n_out)}% (n={n_out}) |")
    print()


def main():
    paths = sys.argv[1:]
    rs = list(rows(paths))
    print("# RQ2 finer directions 1 and 3: trace length and trace shape\n")
    print("Files: " + ", ".join(os.path.basename(p) for p in paths) + "\n")
    length_table(rs)
    shape_table(rs)


if __name__ == "__main__":
    main()
