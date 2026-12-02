"""RQ2 finer direction 4: are inertia errors stable across samples, or random? (read-only)

Reads the finer-4 files (default probe, AAAAB and BAAAA, five samples per item at temperature 0.7,
seeds 0-4, the model card's other sampling settings: top_p 0.95, and top_k 20 for Qwen;
harness/scripts/rq2_finer4.sbatch) and,
optionally, the RQ1 greedy Adversarial default files of the same models.

Per B object (one Adversarial item), k = how many of its 5 samples label B with the A class. A call cut
at its token limit is wrong and never B = A, as in the other tables. Per model (Seen and Unseen
pooled, then by split):
  B = A, B acc.  mean over the samples; 95% bootstrap CI over images (2,000 reps; both orders of an
                 image resampled together)
  k = 0 ... 5    share of items, and in brackets the share expected if every item had the model's mean
                 rate and the samples were independent (binomial)
  repeat         P(B = A in another sample of the same item | B = A in one sample) = sum k(k-1) / (4 sum k).
                 It equals the mean rate if inertia errors are independent draws at one rate for all
                 items, and 1 if an item that errs once errs every time.
  ICC            intraclass correlation of the B = A indicator within items (one-way ANOVA estimator)
  other order    P(B = A in a sample of the same image in the other order | B = A in one sample)
  greedy         mean sample B = A rate on the items the RQ1 greedy run labels B = A, labels otherwise,
                 or leaves cut (the greedy runs used other GPU types: A40 for MiMo, H100 for Qwen)

Usage: python analysis/inertia_stability.py FINER4_FILES... [--rq1 RQ1_ADVERSARIAL_DEFAULT_FILES...] > inertia_stability.md
"""
import argparse
import hashlib
import json
import math
from collections import defaultdict

import numpy as np

MODELS = ["mimo-sft-2508", "mimo-rl-2508", "qwen3vl-8b-thinking"]
NAMES = {"mimo-sft-2508": "MiMo-VL-7B-SFT", "mimo-rl-2508": "MiMo-VL-7B-RL",
         "qwen3vl-8b-thinking": "Qwen3-VL-8B-Thinking"}
SPLITS = {"train": "Seen", "validation": "Unseen"}
M = 5  # samples per item


def b_outcome(r):
    """(B correct, B = A, cut) for an Adversarial row."""
    k = 5 if r["subset"] == "AAAAB" else 1
    pos = r["obj_indices"].index(k)
    gold = r["all_gold_labels"]
    a_cls = gold[1] if k == 1 else gold[0]
    cut = r["finish_reason"][0] == "length"
    return bool(r["tolerant_correct_flags"][pos]) and not cut, (not cut) and r["tolerant_labels"][pos] == a_cls, cut


def item_of(r):
    return (r["split"], r["subset"], int(r["entry_idx"]), r["image_id"])


def load_samples(paths):
    """data[model][item] = {seed: (ok, isA, cut)}"""
    data = defaultdict(lambda: defaultdict(dict))
    for p in paths:
        for line in open(p):
            r = json.loads(line)
            if r["probe"] != "default" or r["subset"] not in ("AAAAB", "BAAAA"):
                continue
            s = r["sampling"]
            assert s["temperature"] == 0.7 and s["seed"] in range(M), (p, r["key"])
            data[r["model"]][item_of(r)][s["seed"]] = b_outcome(r)
    for m, items in data.items():
        bad = [i for i, v in items.items() if len(v) != M]
        assert not bad, f"{m}: {len(bad)} items without {M} samples"
    return data


def load_greedy(paths):
    g = defaultdict(dict)
    for p in paths:
        for line in open(p):
            r = json.loads(line)
            if r["probe"] == "default" and r["subset"] in ("AAAAB", "BAAAA"):
                g[r["model"]][item_of(r)] = b_outcome(r)
    return g


def seed_of(*parts):
    return int(hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()[:8], 16)


def stats(items):
    """items: list of dicts {seed: (ok, isA, cut)}; returns the point estimates."""
    k = np.array([sum(v[s][1] for s in range(M)) for v in items], float)
    ok = np.array([sum(v[s][0] for s in range(M)) for v in items], float)
    cut = np.array([sum(v[s][2] for s in range(M)) for v in items], float)
    n = len(k)
    p = k.sum() / (M * n)
    repeat = (k * (k - 1)).sum() / ((M - 1) * k.sum()) if k.sum() else float("nan")
    msb = M * ((k / M - p) ** 2).sum() / (n - 1)
    msw = (k - k ** 2 / M).sum() / (n * (M - 1))
    icc = (msb - msw) / (msb + (M - 1) * msw) if msb + msw else float("nan")
    return dict(n=n, ba=p, acc=ok.sum() / (M * n), cut=cut.sum() / (M * n), repeat=repeat, icc=icc,
                hist=np.bincount(k.astype(int), minlength=M + 1) / n)


def cross_order(items_by_item):
    """P(B = A in a sample of the other order | B = A in one sample), over images that have both orders."""
    by_img = defaultdict(dict)
    for (split, subset, _, img), v in items_by_item.items():
        by_img[(split, img)][subset] = sum(v[s][1] for s in range(M))
    num = den = 0
    for d in by_img.values():
        if "AAAAB" in d and "BAAAA" in d:
            k1, k2 = d["AAAAB"], d["BAAAA"]
            num += 2 * k1 * k2
            den += M * (k1 + k2)
    return num / den if den else float("nan")


def boot(items_by_item, seed, reps=2000):
    """95% CIs of B = A, repeat and other-order repeat, resampling images (both orders together).
    Each statistic is a ratio of sums over images, so per-image sums are resampled."""
    per = defaultdict(dict)
    for (split, subset, _, img), v in items_by_item.items():
        per[(split, img)][subset] = sum(v[s][1] for s in range(M))
    n, k1, k2, num, den = (np.zeros(len(per)) for _ in range(5))
    for c, d in enumerate(per.values()):
        ks = list(d.values())
        n[c] = len(ks)
        k1[c] = sum(ks)
        k2[c] = sum(k * (k - 1) for k in ks)
        if "AAAAB" in d and "BAAAA" in d:
            num[c] = 2 * d["AAAAB"] * d["BAAAA"]
            den[c] = M * (d["AAAAB"] + d["BAAAA"])
    rng = np.random.default_rng(seed)
    w = np.stack([np.bincount(rng.integers(0, len(per), len(per)), minlength=len(per)) for _ in range(reps)])
    with np.errstate(invalid="ignore", divide="ignore"):
        out = {"ba": w @ k1 / (M * (w @ n)), "repeat": w @ k2 / ((M - 1) * (w @ k1)), "other": w @ num / (w @ den)}
    return {k: (np.nanpercentile(v, 2.5), np.nanpercentile(v, 97.5)) for k, v in out.items()}


def pct(x):
    return "–" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{100 * x:.1f}"


def ci(t):
    return f"[{pct(t[0])}, {pct(t[1])}]"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--rq1", nargs="*", default=[])
    args = ap.parse_args()
    data = load_samples(args.files)
    greedy = load_greedy(args.rq1)

    print("# RQ2 finer direction 4: are inertia errors stable across samples?\n")
    print("Default probe, all Adversarial items (AAAAB and BAAAA), 5 samples per item at temperature 0.7 (seeds 0–4; "
          "the model card's other settings: top_p 0.95, and top_k 20 for Qwen), L40S. k = number of an item's 5 samples that label B with the A class; a "
          "cut call is wrong and never B = A. CIs: 95% bootstrap over images.\n")
    print("**Repeat** = P(B = A in another sample of the same item | B = A in one sample). If inertia errors were "
          "independent draws at one rate for all items, repeat would equal the mean B = A rate; if an item that errs "
          "once erred every time, repeat would be 100%. **Other order** = the same, for a sample of the same image "
          "in the other order (AAAAB vs BAAAA).\n")

    for title, groups in (("## 1. Seen and Unseen pooled", [None]), ("## 2. By split", list(SPLITS))):
        print(title + "\n")
        print("| model | split | items | B acc. % | B = A % [CI] | cut % | repeat % [CI] | other order % [CI] | ICC |")
        print("|---|---|---|---|---|---|---|---|---|")
        for m in MODELS:
            if m not in data:
                continue
            for sp in groups:
                sel = {i: v for i, v in data[m].items() if sp is None or i[0] == sp}
                st = stats(list(sel.values()))
                b = boot(sel, seed_of(m, sp))
                print(f"| {NAMES[m]} | {SPLITS.get(sp, 'both')} | {st['n']} | {pct(st['acc'])} | {pct(st['ba'])} {ci(b['ba'])} | "
                      f"{pct(st['cut'])} | {pct(st['repeat'])} {ci(b['repeat'])} | {pct(cross_order(sel))} {ci(b['other'])} | "
                      f"{st['icc']:.2f} |")
        print()

    print("## 3. How many of the 5 samples label B with A (Seen and Unseen pooled)\n")
    print("Share of items with k = 0 … 5; in brackets, the share expected if every item had the model's mean rate (binomial).\n")
    print("| model | " + " | ".join(f"k = {j}" for j in range(M + 1)) + " | B = A answers on items with k ≥ 4 |")
    print("|---|" + "---|" * (M + 2))
    for m in MODELS:
        if m not in data:
            continue
        items = list(data[m].values())
        st = stats(items)
        p = st["ba"]
        exp = [math.comb(M, j) * p ** j * (1 - p) ** (M - j) for j in range(M + 1)]
        k = np.array([sum(v[s][1] for s in range(M)) for v in items])
        hi = k[k >= 4].sum() / k.sum()
        hi_exp = sum(j * exp[j] for j in (4, 5)) / sum(j * exp[j] for j in range(M + 1))
        cells = " | ".join(f"{pct(st['hist'][j])} ({pct(exp[j])})" for j in range(M + 1))
        print(f"| {NAMES[m]} | {cells} | {pct(hi)} ({pct(hi_exp)}) |")
    print()

    if greedy:
        print("## 4. Against the RQ1 greedy run (Seen and Unseen pooled)\n")
        print("Items grouped by the greedy RQ1 Default answer for B (A40 for MiMo, H100 for Qwen); mean B = A rate over "
              "their 5 samples, and the share of items with B = A in at least 3 of 5 samples.\n")
        print("| model | greedy B = A: items | sample B = A % | ≥ 3 of 5 % | greedy other answer: items | sample B = A % | ≥ 3 of 5 % | greedy cut: items | sample B = A % |")
        print("|---|---|---|---|---|---|---|---|---|")
        for m in MODELS:
            if m not in data or m not in greedy:
                continue
            grp = defaultdict(list)
            for it, v in data[m].items():
                g = greedy[m].get(it)
                if g is None:
                    continue
                grp["cut" if g[2] else ("A" if g[1] else "other")].append(sum(v[s][1] for s in range(M)))

            def rate(ks):
                return pct(sum(ks) / (M * len(ks))) if ks else "–"

            def maj(ks):
                return pct(sum(x >= 3 for x in ks) / len(ks)) if ks else "–"
            print(f"| {NAMES[m]} | {len(grp['A'])} | {rate(grp['A'])} | {maj(grp['A'])} | {len(grp['other'])} | "
                  f"{rate(grp['other'])} | {maj(grp['other'])} | {len(grp['cut'])} | {rate(grp['cut'])} |")


if __name__ == "__main__":
    main()
