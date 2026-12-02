"""RQ2 thinking-budget sweep: Figure 2 and its table (read-only).

Reads the sweep files (default probe on AAAAB, BAAAA and heterogenous, one file per model, split
and budget, from harness/scripts/run.sbatch with --budget N or --no-think) and, optionally, the
RQ1 default files of the same models as a reference point.

Per model, split and condition (budget 0/128/512/2048/8192, /no_think, RQ1):
  B accuracy   share of odd objects B (box 5 in AAAAB, box 1 in BAAAA) answered correctly
  B = A        share of B objects answered with the A class (inertia)
  control      per-object accuracy on Heterogeneous items (no inertia possible)
A call that ends at its token limit (finish_reason "length") is wrong for every object it answers
and never counts as B = A, as in the RQ1 tables. Under truncate-and-close this happens only when
the 128-token answer is itself cut; in the RQ1 reference it is a call cut inside its reasoning.
CIs: 95% percentile bootstrap over images (2,000 reps; both orders of an Adversarial image are
resampled together). Paired tests: exact McNemar on the same B objects, budget N vs 8192.

Usage:
  python analysis/budget_curve.py --out-dir DIR SWEEP_FILES... [--rq1 RQ1_DEFAULT_FILES...] > DIR/budget_tables.md
Writes DIR/budget_table2.csv and DIR/budget_fig2.png (+ .pdf; needs matplotlib).
"""
import argparse
import csv
import hashlib
import json
import math
import os
from collections import defaultdict

import numpy as np

BUDGETS = [0, 128, 512, 2048, 8192]
MODELS = ["mimo-sft-2508", "mimo-rl-2508", "qwen3vl-8b-thinking"]
NAMES = {"mimo-sft-2508": "MiMo-VL-7B-SFT", "mimo-rl-2508": "MiMo-VL-7B-RL",
         "qwen3vl-8b-thinking": "Qwen3-VL-8B-Thinking"}
COLORS = {"mimo-sft-2508": "#2a78d6", "mimo-rl-2508": "#eb6834", "qwen3vl-8b-thinking": "#1baf7a"}
SPLITS = {"train": "Seen", "validation": "Unseen"}


def condition(r, rq1):
    if rq1:
        return "rq1"
    if r.get("no_think"):
        return "nothink"
    return f"b{r['budget']}"


def collect(paths, rq1=False):
    """cells[(model, split, cond)] = dict(adv={image: [(ok, isA)...]}, het={image: [ok...]}, b={pairkey: (ok, isA)},
    think=[tokens], forced=[bool], cut=[bool])"""
    cells = defaultdict(lambda: {"adv": defaultdict(list), "het": defaultdict(list), "b": {},
                                 "think": [], "forced": [], "cut": []})
    for p in paths:
        for line in open(p):
            r = json.loads(line)
            if r["probe"] != "default" or r["subset"] not in ("AAAAB", "BAAAA", "heterogenous"):
                continue  # the RQ1 files also hold In-the-Wild and Homogeneous rows
            c = cells[(r["model"], r["split"], condition(r, rq1))]
            cut = r["finish_reason"][0] == "length"
            c["think"].append(r["thinking_tokens"][0])
            c["forced"].append(bool(r["forced_close"][0]))
            c["cut"].append(cut)
            if r["subset"] in ("AAAAB", "BAAAA"):
                k = 5 if r["subset"] == "AAAAB" else 1
                pos = r["obj_indices"].index(k)
                gold5 = r["all_gold_labels"]
                a_cls = gold5[1] if k == 1 else gold5[0]
                ok = bool(r["tolerant_correct_flags"][pos]) and not cut
                is_a = (not cut) and r["tolerant_labels"][pos] == a_cls
                c["adv"][r["image_id"]].append((ok, is_a, cut))
                c["b"][(r["split"], r["subset"], r["entry_idx"], r["image_id"])] = (ok, is_a)
            elif r["subset"] == "heterogenous":
                c["het"][r["image_id"]].append([bool(f) and not cut for f in r["tolerant_correct_flags"]])
    return cells


def seed_of(*parts):
    return int(hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()[:8], 16)


def boot(per_image, seed, reps=2000):
    """per_image: list of (numerator, denominator). Point estimate and 95% percentile CI, in %."""
    if not per_image:
        return None, None, None
    num = np.array([x[0] for x in per_image], float)
    den = np.array([x[1] for x in per_image], float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(num), size=(reps, len(num)))
    stats = num[idx].sum(1) / den[idx].sum(1)
    return 100 * num.sum() / den.sum(), 100 * np.percentile(stats, 2.5), 100 * np.percentile(stats, 97.5)


def mcnemar(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def summarize(cells):
    out = {}
    for key, c in cells.items():
        m, sp, cond = key
        adv = list(c["adv"].values())
        acc = boot([(sum(o for o, _, _ in v), len(v)) for v in adv], seed_of(*key, "acc"))
        ba = boot([(sum(a for _, a, _ in v), len(v)) for v in adv], seed_of(*key, "ba"))
        unc = [x for v in adv for x in v if not x[2]]
        het = boot([(sum(sum(x) for x in v), sum(len(x) for x in v)) for v in c["het"].values()], seed_of(*key, "het"))
        out[key] = {"n_b": sum(len(v) for v in adv), "n_het_img": len(c["het"]), "acc": acc, "ba": ba, "het": het,
                    "n_unc": len(unc), "acc_unc": 100 * np.mean([x[0] for x in unc]) if unc else None,
                    "ba_unc": 100 * np.mean([x[1] for x in unc]) if unc else None,
                    "think_med": float(np.median(c["think"])) if c["think"] else None,
                    "forced": 100 * np.mean(c["forced"]) if c["forced"] else None,
                    "cut": 100 * np.mean(c["cut"]) if c["cut"] else None}
    return out


def fmt(t):
    return "–" if t[0] is None else f"{t[0]:.1f} [{t[1]:.1f}, {t[2]:.1f}]"


def tests(cells):
    """budget N (and /no_think, RQ1) vs budget 8192 on the same B objects."""
    rows = []
    for (m, sp, cond), c in sorted(cells.items()):
        ref = cells.get((m, sp, "b8192"))
        if cond == "b8192" or ref is None:
            continue
        common = sorted(set(c["b"]) & set(ref["b"]))
        if not common:
            continue
        for meas, j in (("B accuracy", 0), ("B = A", 1)):
            b = sum(c["b"][k][j] and not ref["b"][k][j] for k in common)
            cc = sum(ref["b"][k][j] and not c["b"][k][j] for k in common)
            diff = 100 * (sum(ref["b"][k][j] for k in common) - sum(c["b"][k][j] for k in common)) / len(common)
            rows.append({"model": m, "split": sp, "cond": cond, "measure": meas, "n": len(common),
                         "x_only": b, "y_only": cc, "diff_8192_minus_x": diff, "p": mcnemar(b, cc)})
    # Holm over the comparisons of one model with budget 8192 for one measure (both splits)
    fam = defaultdict(list)
    for t in rows:
        fam[(t["model"], t["measure"])].append(t)
    for ts in fam.values():
        ts.sort(key=lambda t: t["p"])
        run = 0.0
        for i, t in enumerate(ts):
            run = max(run, min(1.0, (len(ts) - i) * t["p"]))
            t["p_holm"] = run
    return rows


COND_ORDER = ["nothink"] + [f"b{b}" for b in BUDGETS] + ["rq1"]
COND_LABEL = {"nothink": "/no_think", "rq1": "RQ1 run (cut = wrong)", **{f"b{b}": f"budget {b}" for b in BUDGETS}}


def write_tables(summ, trows, out_dir):
    keys = sorted(summ, key=lambda k: (MODELS.index(k[0]) if k[0] in MODELS else 9, k[1], COND_ORDER.index(k[2])))
    print("## (a) B accuracy, B = A and the Heterogeneous control by budget (%)\n")
    print("Tolerant parse; cut calls wrong. 95% CI = bootstrap over images. Thinking tokens = median per call; "
          "forced = share of calls closed by truncate-and-close; cut = share of calls ending at a token limit "
          "(under truncate-and-close: the 128-token answer was cut, which happens when the model keeps reasoning "
          "after the forced close). 'Uncut B' columns: the same rates over B objects whose call was not cut.\n")
    print("| model | split | condition | n B | B accuracy [95% CI] | B = A [95% CI] | control acc. [95% CI] | thinking tokens | forced % | cut % | uncut B: n / acc. / B = A |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    with open(os.path.join(out_dir, "budget_table2.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["model", "split", "condition", "n_b", "b_acc", "b_acc_lo", "b_acc_hi", "b_eq_a", "b_eq_a_lo",
                    "b_eq_a_hi", "control_acc", "control_lo", "control_hi", "thinking_tokens_median", "forced_pct", "cut_pct",
                    "n_b_uncut", "b_acc_uncut", "b_eq_a_uncut"])
        for k in keys:
            s = summ[k]
            print(f"| {NAMES.get(k[0], k[0])} | {SPLITS[k[1]]} | {COND_LABEL[k[2]]} | {s['n_b']} | {fmt(s['acc'])} | "
                  f"{fmt(s['ba'])} | {fmt(s['het'])} | {s['think_med']:.0f} | {s['forced']:.1f} | {s['cut']:.1f} | "
                  f"{s['n_unc']} / {s['acc_unc']:.1f} / {s['ba_unc']:.1f} |")
            w.writerow([k[0], k[1], k[2], s["n_b"], *[None if v is None else round(v, 2) for v in s["acc"]],
                        *[None if v is None else round(v, 2) for v in s["ba"]],
                        *[None if v is None else round(v, 2) for v in s["het"]],
                        s["think_med"], None if s["forced"] is None else round(s["forced"], 1),
                        None if s["cut"] is None else round(s["cut"], 1),
                        s["n_unc"], None if s["acc_unc"] is None else round(s["acc_unc"], 2),
                        None if s["ba_unc"] is None else round(s["ba_unc"], 2)])
    print("\n## (b) Paired tests against budget 8192 (same B objects)\n")
    print("Exact two-sided McNemar on discordant B objects; diff = rate at 8192 minus rate at the condition, in points. "
          "Holm p: adjusted over one model's comparisons with 8192 for one measure, both splits.\n")
    print("| model | split | condition | measure | n | only at condition | only at 8192 | diff | p | Holm p |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for t in sorted(trows, key=lambda t: (MODELS.index(t["model"]) if t["model"] in MODELS else 9, t["split"],
                                         COND_ORDER.index(t["cond"]), t["measure"])):
        print(f"| {NAMES.get(t['model'], t['model'])} | {SPLITS[t['split']]} | {COND_LABEL[t['cond']]} | {t['measure']} | "
              f"{t['n']} | {t['x_only']} | {t['y_only']} | {t['diff_8192_minus_x']:+.1f} | {t['p']:.2g} | {t['p_holm']:.2g} |")


def figure(summ, out_dir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ink, muted, grid = "#0b0b0b", "#52514e", "#e6e5e1"
    plt.rcParams.update({"font.size": 9, "axes.edgecolor": muted, "axes.labelcolor": ink, "xtick.color": muted,
                         "ytick.color": muted, "text.color": ink, "axes.spines.top": False, "axes.spines.right": False})
    cols = [("acc", "B accuracy (%)"), ("ba", "B answered with the A class (%)"), ("het", "Control: Heterogeneous accuracy (%)")]
    splits = [s for s in SPLITS if any(k[1] == s for k in summ)]
    fig, axes = plt.subplots(len(splits), 3, figsize=(10.5, 3.1 * len(splits)), squeeze=False, sharex=True, sharey="col")
    models = [m for m in MODELS if any(k[0] == m for k in summ)]
    dodge = {m: (i - (len(models) - 1) / 2) * 0.07 for i, m in enumerate(models)}
    for i, sp in enumerate(splits):
        for j, (meas, title) in enumerate(cols):
            ax = axes[i][j]
            ax.grid(axis="y", color=grid, linewidth=0.8)
            ax.set_axisbelow(True)
            for m in models:
                xs, ys, lo, hi = [], [], [], []
                for x, b in enumerate(BUDGETS):
                    s = summ.get((m, sp, f"b{b}"))
                    if s and s[meas][0] is not None:
                        xs.append(x + dodge[m]); ys.append(s[meas][0]); lo.append(s[meas][0] - s[meas][1]); hi.append(s[meas][2] - s[meas][0])
                if xs:
                    ax.errorbar(xs, ys, yerr=[lo, hi], color=COLORS[m], lw=2, marker="o", ms=5, capsize=0,
                                elinewidth=1.2, label=NAMES[m], zorder=3)
                for cond, x, mk in (("nothink", -0.35, "s"), ("rq1", len(BUDGETS) - 1 + 0.35, "D")):
                    s = summ.get((m, sp, cond))
                    if s and s[meas][0] is not None:
                        ax.errorbar([x + dodge[m]], [s[meas][0]], yerr=[[s[meas][0] - s[meas][1]], [s[meas][2] - s[meas][0]]],
                                    color=COLORS[m], marker=mk, ms=5.5, mfc="white", mew=1.4, elinewidth=1.0, ls="none", zorder=3)
            ax.set_xticks(range(len(BUDGETS)), [str(b) for b in BUDGETS])
            ax.set_xlim(-0.6, len(BUDGETS) - 0.4)
            if i == 0:
                ax.set_title(title, fontsize=9.5, loc="left", color=ink)
            if j == 0:
                ax.set_ylabel(f"{SPLITS[sp]}", fontsize=9.5)
            if i == len(splits) - 1:
                ax.set_xlabel("thinking budget (tokens)")
    handles, labels = axes[0][0].get_legend_handles_labels()
    from matplotlib.lines import Line2D
    handles += [Line2D([], [], color=muted, marker="s", mfc="white", ls="none"), Line2D([], [], color=muted, marker="D", mfc="white", ls="none")]
    labels += ["MiMo /no_think (no budget)", "RQ1 run, 8,192 cap, cut = wrong"]
    fig.legend(handles, labels, loc="lower center", ncol=5, frameon=False, fontsize=8.5)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(out_dir, f"budget_fig2.{ext}"), dpi=200)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--rq1", nargs="*", default=[])
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--no-figure", action="store_true")
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    cells = collect(args.files)
    cells.update(collect(args.rq1, rq1=True))
    summ = summarize(cells)
    print("# RQ2 thinking-budget sweep\n")
    print("Files: " + ", ".join(os.path.basename(p) for p in args.files + args.rq1) + "\n")
    write_tables(summ, tests(cells), args.out_dir)
    if not args.no_figure:
        figure(summ, args.out_dir)


if __name__ == "__main__":
    main()
