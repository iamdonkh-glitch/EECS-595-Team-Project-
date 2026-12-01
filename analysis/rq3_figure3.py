#!/usr/bin/env python
"""RQ3 Figure 3 and finer directions 1-3: model correctness and B=A against object covariates.

Covariates per object, from ROPE's annotation files (box coordinates and image size are in the frame of
the entry's `size` field):
  size        box area as a share of the image (log10 in the models)
  area rank   rank of the box's area among the five boxes (1 = largest; ties share the lower rank)
  centre      distance of the box centre from the image centre in normalised coordinates
              ((x/W, y/H)), divided by the centre-to-corner distance: 0 = centre, 1 = corner
  frequency   training images that contain the gold class in its source dataset (COCO 2017 train; for
              ADE, the 150-class ADE20K scene-parsing table), from results/rq3/class_frequency.csv;
              log10, z-scored within each source, since the two datasets differ in size. ADE parts and a
              few small classes have no count, so models with frequency use the objects that have one.
Finer directions (Adversarial B boxes):
  similarity  cosine between the class names of A and B (sentence-transformers/all-mpnet-base-v2,
              harness/configs/class_similarity.json from branch rq2/forcing-probes, commit df9d74d)
  gap         distance from the B box to the nearest A box: the gap between the two rectangles (0 if they
              touch or overlap), divided by the image diagonal
  single      whether the same model labels the object correctly when it is asked alone (single probe),
              used as a covariate for the default probe

Outcomes: correct (tolerant parse, token-limit rule: a truncated object is wrong) for every object, and
B=A for B boxes (truncated B boxes are left out, since a cut call has no label). Every fit is repeated with
the strict (official moh) parse as a robustness check; the figures use the tolerant parse.

Models: logistic regression fitted by GEE (binomial, logit link, exchangeable working correlation) with the
picture as the group (split + PNG stem, so the AAAAB and BAAAA versions of a picture and its five boxes
form one group), cluster-robust standard errors. Continuous covariates are z-scored inside each fit, so an
odds ratio is per one standard deviation; area rank is per rank step. One fit per model x probe.

  python analysis/rq3_figure3.py --similarity class_similarity.json [--out-dir DIR] [--rope-dir DIR] \
      [jsonl ...] > results/rq3/rq3_figure3.md
  # needs numpy, pandas, statsmodels and matplotlib (not in the team venv)

Writes DIR/rq3_figure3.png (correctness by covariate), DIR/rq3_figure3_finer.png (B=A by covariate),
DIR/rq3_regression.csv (every coefficient) and DIR/rq3_covariates.csv (one line per object and picture).
"""
import argparse
import csv
import importlib.util
import json
import math
import os
import sys
import warnings

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rq3_table3", os.path.join(HERE, "rq3_table3.py"))
rq3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rq3)

COLORS = {"mimo-sft-2508": "#1f77b4", "mimo-rl-2508": "#d62728", "qwen3vl-8b-instruct": "#2ca02c",
          "qwen3vl-8b-thinking": "#9467bd"}
N_BINS = 5


def geometry(entry):
    """Per box: size share, area rank, centre distance; plus the boxes as (x0, y0, x1, y1)."""
    W, H = float(entry["size"]["width"]), float(entry["size"]["height"])
    boxes = []
    for o in entry["objects"]:
        b = o["bndbox"]
        x0, x1 = sorted((min(W, max(0.0, float(b["xmin"]))), min(W, max(0.0, float(b["xmax"])))))
        y0, y1 = sorted((min(H, max(0.0, float(b["ymin"]))), min(H, max(0.0, float(b["ymax"])))))
        boxes.append((x0, y0, x1, y1))
    areas = [(x1 - x0) * (y1 - y0) for x0, y0, x1, y1 in boxes]
    out = []
    for (x0, y0, x1, y1), a in zip(boxes, areas):
        cx, cy = (x0 + x1) / 2 / W, (y0 + y1) / 2 / H
        out.append({"size": max(a, 1.0) / (W * H), "rank": 1 + sum(o > a for o in areas),
                    "centre": math.hypot(cx - 0.5, cy - 0.5) / math.hypot(0.5, 0.5)})
    return out, boxes, math.hypot(W, H)


def rect_gap(a, b):
    dx = max(0.0, max(a[0], b[0]) - min(a[2], b[2]))
    dy = max(0.0, max(a[1], b[1]) - min(a[3], b[3]))
    return math.hypot(dx, dy)


def load_similarity(path):
    d = json.load(open(path))
    out = {}
    for key, v in d["lists"].items():
        idx = {c.lower(): i for i, c in enumerate(v["classes"])}
        out[key] = (idx, v["cos"])
    return out


def load_frequency(path):
    out = {}
    for r in csv.DictReader(open(path)):
        if r["train_images"]:
            out[(r["data_source"], r["class"])] = int(r["train_images"])
    return out


def build_table(cells, entries, sim, freq, parser="tolerant"):
    """One dict per (model, probe, object), with categories from the given parser."""
    rows = []
    for (model, probe, split, sub, prs), cell in cells.items():
        if prs != parser:
            continue
        single = cells.get((model, "single", split, sub, parser), {})
        for (idx, img), cats in cell.items():
            e = entries[(split, sub, idx)]
            geo, boxes, diag = geometry(e)
            gold = [o["name"].lower() for o in e["objects"]]
            src = e["data_source"]
            b_box = rq3.B_BOX.get(sub)
            a_cls = rq3.a_class(sub, gold) if b_box else None
            s_cats = single.get((idx, img))
            for k, cat in enumerate(cats, 1):
                g = geo[k - 1]
                f = freq.get((src, gold[k - 1]))
                r = {"model": model, "probe": probe, "split": split, "subset": sub, "entry_idx": idx,
                     "image_id": img, "box": k, "source": src, "cluster": f"{split}/{img}", "gold": gold[k - 1],
                     "category": cat, "correct": int(cat == "correct"), "size": g["size"], "rank": g["rank"],
                     "centre": g["centre"], "freq": f if f else float("nan"),
                     "single_correct": (int(s_cats[k - 1] == "correct") if s_cats else float("nan")),
                     "is_b": int(b_box == k)}
                if b_box == k:
                    idx_map, cos = sim[f"{split}/{src}"]
                    bi, ai = idx_map.get(gold[k - 1]), idx_map.get(a_cls)
                    r["sim_ab"] = cos[ai][bi] if bi is not None and ai is not None else float("nan")
                    r["gap_ab"] = min(rect_gap(boxes[k - 1], boxes[j]) for j in range(5) if j != k - 1) / diag
                    r["b_eq_a"] = int(cat == "b_eq_a")
                rows.append(r)
    return rows


def fit(df, formula, label):
    import statsmodels.api as sm
    import statsmodels.formula.api as smf
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        m = smf.gee(formula, groups="cluster", data=df, family=sm.families.Binomial(),
                    cov_struct=sm.cov_struct.Exchangeable())
        res = m.fit(maxiter=100)
    ci = res.conf_int()
    out = []
    for term in res.params.index:
        if term == "Intercept":
            continue
        out.append({"fit": label, "term": term, "or": math.exp(res.params[term]),
                    "lo": math.exp(ci.loc[term, 0]), "hi": math.exp(ci.loc[term, 1]),
                    "p": float(res.pvalues[term]), "n": int(res.nobs), "groups": int(df["cluster"].nunique())})
    return out


def zcols(df, cols):
    df = df.copy()
    for c in cols:
        v = df[c]
        df["z_" + c] = (v - v.mean()) / v.std()
    return df


def binned(ax, df, xcol, ycol, models, probes, log=False, discrete=False, xlabel=""):
    if discrete:
        edges = None
        keys = sorted(df[xcol].dropna().unique())
    else:
        x = np.log10(df[xcol]) if log else df[xcol]
        edges = np.nanquantile(x, np.linspace(0, 1, N_BINS + 1))
    for m in models:
        for p in probes:
            d = df[(df.model == m) & (df.probe == p)]
            if d.empty:
                continue
            if discrete:
                xs = keys
                ys = [d.loc[d[xcol] == k, ycol].mean() for k in keys]
            else:
                xv = np.log10(d[xcol]) if log else d[xcol]
                b = np.clip(np.digitize(xv, edges[1:-1]), 0, N_BINS - 1)
                xs = [np.nanmedian(xv[b == i]) for i in range(N_BINS)]
                ys = [d[ycol][b == i].mean() for i in range(N_BINS)]
            ax.plot(xs, [100 * y for y in ys], marker="o", color=COLORS.get(m, "gray"),
                    linestyle="-" if p == "default" else "--", label=f"{m}, {p}")
    ax.set_xlabel(xlabel)
    ax.grid(alpha=0.3)


def main(argv=None):
    import pandas as pd
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--similarity", required=True, help="class_similarity.json (branch rq2/forcing-probes)")
    ap.add_argument("--frequency", default=os.path.join(rq3.RESULTS, "rq3", "class_frequency.csv"))
    ap.add_argument("--out-dir", default=os.path.join(rq3.RESULTS, "rq3"))
    ap.add_argument("--rope-dir", default=os.environ.get("ROPE_DIR"))
    args = ap.parse_args(argv)
    if not args.rope_dir:
        sys.exit("pass --rope-dir or set ROPE_DIR")
    paths = args.paths or rq3.default_paths()
    rows = rq3.load_rows(paths)
    cells, _ = rq3.build(rows, rq3.load_rope(args.rope_dir))
    entries = {}
    for split in rq3.SPLITS:
        for sub, fn in rq3.JSON_FILES.items():
            for i, e in enumerate(json.load(open(os.path.join(args.rope_dir, split, fn)))):
                entries[(split, sub, i)] = e
    sim, freq = load_similarity(args.similarity), load_frequency(args.frequency)
    df = pd.DataFrame(build_table(cells, entries, sim, freq, "tolerant"))
    df_strict = pd.DataFrame(build_table(cells, entries, sim, freq, "strict"))
    models = [m for m in rq3.MODELS if m in set(df.model)]
    os.makedirs(args.out_dir, exist_ok=True)
    # covariates do not depend on the model: one line per object
    obj_cols = ["split", "subset", "entry_idx", "image_id", "box", "source", "gold", "cluster", "size", "rank",
                "centre", "freq", "is_b", "sim_ab", "gap_ab"]
    df[obj_cols].drop_duplicates(["split", "subset", "entry_idx", "box"]).sort_values(
        ["split", "subset", "entry_idx", "box"]).to_csv(os.path.join(args.out_dir, "rq3_covariates.csv"),
                                                         index=False, float_format="%.6g")
    for d_ in (df, df_strict):
        # log10 frequency, z-scored within each source over the objects that have a count
        d_["lfreq"] = np.log10(d_["freq"])
        d_["freq_z"] = d_.groupby("source")["lfreq"].transform(lambda v: (v - v.mean()) / v.std())
    person = df["gold"] == "person"  # the most frequent class of both sources

    # ---------------------------------------------------------------- regressions
    results = run_fits(df, models)
    results_strict = run_fits(df_strict, models)
    with open(os.path.join(args.out_dir, "rq3_regression.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["parser", "outcome", "model", "probe", "sample", "term", "odds_ratio", "ci_lo", "ci_hi", "p", "n",
                    "groups"])
        for parser, res in (("tolerant", results), ("strict", results_strict)):
            for r in res:
                o, m, p, s = [x.strip() for x in r["fit"].split("|")]
                w.writerow([parser, o, m, p, s, r["term"], f"{r['or']:.4f}", f"{r['lo']:.4f}", f"{r['hi']:.4f}",
                            f"{r['p']:.3g}", r["n"], r["groups"]])
    _figures_and_report(df, person, models, results, results_strict, paths, args, plt)


def run_fits(df, models):
    """Every regression of one parser's table."""
    person = df["gold"] == "person"
    results = []
    base = "z_lsize + rank + z_centre + C(subset) + C(split) + C(source)"
    for m in models:
        for p in rq3.PROBES:
            d = df[(df.model == m) & (df.probe == p)].copy()
            d["lsize"] = np.log10(d["size"])
            d = zcols(d, ["lsize", "centre"])
            results += fit(d, "correct ~ " + base, f"correct | {m} | {p} | all objects")
            fq = "correct ~ z_lsize + rank + z_centre + z_lfreq + C(subset) + C(split)"
            for label, keep, src_term in (
                    ("objects with a count, with frequency", d["freq"].notna(), True),
                    ("objects with a count except person, with frequency", d["freq"].notna() & ~person.loc[d.index], True),
                    ("COCO objects, with frequency", d["freq"].notna() & (d.source == "COCO"), False),
                    ("ADE objects with a count, with frequency", d["freq"].notna() & (d.source == "ADE"), False)):
                dq = d[keep].copy()
                dq["lfreq"] = dq.groupby("source")["lfreq"].transform(lambda v: (v - v.mean()) / v.std())
                dq = zcols(dq, ["lsize", "centre", "lfreq"])
                results += fit(dq, fq + (" + C(source)" if src_term else ""), f"correct | {m} | {p} | {label}")
            if p == "default":
                ds = d[d["single_correct"].notna()]
                results += fit(ds, "correct ~ single_correct + " + base,
                               f"correct | {m} | {p} | all objects, with single-object correctness")
            b = d[(d.is_b == 1) & (d.category != "truncated")].copy()
            b = zcols(b, ["lsize", "centre", "sim_ab", "gap_ab"])
            fb = "b_eq_a ~ z_lsize + rank + z_centre + z_sim_ab + z_gap_ab + C(subset) + C(split) + C(source)"
            results += fit(b, fb, f"B=A | {m} | {p} | B boxes")
            if p == "default":
                results += fit(b[b["single_correct"].notna()], fb.replace("b_eq_a ~ ", "b_eq_a ~ single_correct + "),
                               f"B=A | {m} | {p} | B boxes, with single-object correctness")
    return results


def _figures_and_report(df, person, models, results, results_strict, paths, args, plt):
    # ---------------------------------------------------------------- figures (tolerant parse)
    fig, axes = plt.subplots(1, 4, figsize=(18, 4.6), sharey=True)
    binned(axes[0], df, "size", "correct", models, rq3.PROBES, log=True, xlabel="box area / image area (log10)")
    binned(axes[1], df, "rank", "correct", models, rq3.PROBES, discrete=True, xlabel="area rank among the 5 boxes (1 = largest)")
    binned(axes[2], df, "centre", "correct", models, rq3.PROBES, xlabel="distance from image centre\n(0 = centre, 1 = corner)")
    binned(axes[3], df[df["freq"].notna() & ~person], "freq_z", "correct", models, rq3.PROBES,
           xlabel="class frequency (log10 training images,\nz-scored within COCO / ADE; person left out)")
    axes[0].set_ylabel("per-object accuracy, tolerant (%)")
    h, lab = axes[0].get_legend_handles_labels()
    fig.legend(h, lab, loc="lower center", ncol=4, fontsize=8)
    fig.tight_layout(rect=(0, 0.1, 1, 1))
    fig.savefig(os.path.join(args.out_dir, "rq3_figure3.png"), dpi=150)
    plt.close(fig)

    b_all = df[(df.is_b == 1) & (df.category != "truncated")]
    fig, axes = plt.subplots(1, 4, figsize=(18, 4.6), sharey=True)
    binned(axes[0], b_all, "sim_ab", "b_eq_a", models, rq3.PROBES, xlabel="cosine similarity of class names A and B")
    binned(axes[1], b_all, "gap_ab", "b_eq_a", models, rq3.PROBES, xlabel="gap from B box to nearest A box / image diagonal")
    binned(axes[2], b_all[b_all.probe == "default"], "single_correct", "b_eq_a", models, ["default"], discrete=True,
           xlabel="B correct when asked alone (single probe); default probe only")
    binned(axes[3], b_all, "size", "b_eq_a", models, rq3.PROBES, log=True, xlabel="B box area / image area (log10)")
    axes[0].set_ylabel("B labelled A (% of uncut B boxes)")
    h, lab = axes[0].get_legend_handles_labels()
    fig.legend(h, lab, loc="lower center", ncol=4, fontsize=8)
    fig.tight_layout(rect=(0, 0.1, 1, 1))
    fig.savefig(os.path.join(args.out_dir, "rq3_figure3_finer.png"), dpi=150)
    plt.close(fig)

    # ---------------------------------------------------------------- report
    print("# RQ3 Figure 3: correctness and B=A by object covariate\n")
    print(f"Files ({len(paths)}): " + ", ".join(os.path.basename(p) for p in paths) + "\n")
    print("Logistic regressions fitted by GEE with the picture as the group (exchangeable working correlation, "
          "cluster-robust SEs). Odds ratios per 1 SD for z_ terms, per rank step for `rank` (1 = largest box), "
          "and for single_correct = 1 vs 0. Subset, split and source enter as fixed effects (not shown; in the CSV). "
          "Frequency: training images with the class (COCO 2017 train; ADE20K 150-class table), log10, z-scored "
          "within each source.\n")
    shown = ("z_lsize", "rank", "z_centre", "z_lfreq", "single_correct", "z_sim_ab", "z_gap_ab")
    names = {"z_lsize": "size (log)", "rank": "area rank", "z_centre": "centre distance", "z_lfreq": "frequency (log)",
             "single_correct": "correct alone", "z_sim_ab": "A-B similarity", "z_gap_ab": "B-A gap"}
    print_tables(results, shown, names, {"correct": "(a) Correct", "B=A": "(b) B labelled A (uncut B boxes)"})
    print("`*`: p < 0.05 (Wald, cluster-robust; not adjusted for multiple fits).\n")
    print("## Strict parse (robustness)\n")
    print("The same fits with correctness and B=A read from ROPE's official (strict) parser instead of the tolerant "
          "one. Truncated objects are wrong and truncated B boxes are left out, as above. The figures use the "
          "tolerant parse only.\n")
    print_tables(results_strict, shown, names, {"correct": "(c) Correct, strict parse",
                                                "B=A": "(d) B labelled A (uncut B boxes), strict parse"})
    print("`*`: p < 0.05 (Wald, cluster-robust; not adjusted for multiple fits).\n")


def print_tables(results, shown, names, titles):
    fits = []
    for r in results:
        if r["fit"] not in fits:
            fits.append(r["fit"])
    for outcome in ("correct", "B=A"):
        print(f"## {titles[outcome]}\n")
        cols = [t for t in shown if any(r["term"] == t and r["fit"].startswith(outcome) for r in results)]
        print("| model | probe | sample | n (groups) | " + " | ".join(names[c] for c in cols) + " |")
        print("|---|---|---|---|" + "---|" * len(cols))
        for f in fits:
            if not f.startswith(outcome):
                continue
            rs = {r["term"]: r for r in results if r["fit"] == f}
            _, m, p, s = [x.strip() for x in f.split("|")]
            any_r = next(iter(rs.values()))
            cells_ = []
            for c in cols:
                if c in rs:
                    r = rs[c]
                    star = "*" if r["p"] < 0.05 else ""
                    cells_.append(f"{r['or']:.2f} [{r['lo']:.2f}, {r['hi']:.2f}]{star}")
                else:
                    cells_.append("-")
            print(f"| {m} | {p} | {s} | {any_r['n']} ({any_r['groups']}) | " + " | ".join(cells_) + " |")
        print()


if __name__ == "__main__":
    main()
