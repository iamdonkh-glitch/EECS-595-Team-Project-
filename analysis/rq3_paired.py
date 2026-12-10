#!/usr/bin/env python
"""RQ3 paired tests (read-only): does an error category become more or less frequent between two
conditions on the same objects? Two families of comparisons, each on the categories of
analysis/rq3_table3.py:

  (a) reasoning vs non-reasoning version: mimo-sft-2508 -> mimo-rl-2508, qwen3vl-8b-instruct ->
      qwen3vl-8b-thinking; per probe and split, all five subsets pooled.
  (b) single -> default inside each model; per split, all five subsets pooled.
  (c), (d) the same two families for B=A on the odd box B of Adversarial, per order (AAAAB, BAAAA).

  source harness/env.sh
  python analysis/rq3_paired.py [--out-dir DIR] [--rope-dir DIR] [jsonl ...] > results/rq3/rq3_paired.md
  # default input: results/*/rq1_*.jsonl; default DIR: results/rq3 (writes rq3_paired.csv)

Statistics, as in analysis/rq1_table.py:
  - Unit: one scored object (box), matched on (split, subset, entry_idx, image_id, box). B=A tests use
    the one B box per image.
  - x -> y: rate of the category under x and under y, in % of the matched objects; diff = y - x, points.
  - McNemar: exact two-sided test on discordant objects (b = in the category under x only, c = under y
    only). It treats the boxes of an image as independent.
  - CI: 95% percentile bootstrap of the diff (2,000 reps, seed 0), resampling images. An image is the
    PNG stem inside one split, so the AAAAB and BAAAA versions of a picture are drawn together.
  - Holm: inside each family (one table), separately per parser.
  - "uncut" column: the tolerant diff on the objects that neither condition's call cut. A truncated
    object cannot carry a label, so this shows how much of a label-category diff comes from truncation.
    It has no CI or test.
"""
import argparse
import collections
import csv
import importlib.util
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rq3_table3", os.path.join(HERE, "rq3_table3.py"))
rq3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rq3)

PAIRS = [("mimo-sft-2508", "mimo-rl-2508"), ("qwen3vl-8b-instruct", "qwen3vl-8b-thinking")]
TEST_CATS = ["truncated", "borrowed", "in_image", "invented", "off_list"]
REPS = 2000


def mcnemar_exact(b, c):
    """Copied from analysis/rq1_table.py: two-sided exact McNemar p-value."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(0, k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def holm(ps):
    """Holm-adjusted p-values, in the input order."""
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    out, running = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        out[i] = running
    return out


def objects(cells, model, probe, split, parser, subsets, box=None):
    """{(subset, entry_idx, image_id, box): category}. box = only that box position per subset."""
    out = {}
    for sub in subsets:
        for (idx, img), cats in cells.get((model, probe, split, sub, parser), {}).items():
            for k, c in enumerate(cats, 1):
                if box is None or k == box[sub]:
                    out[(sub, idx, img, k)] = c
    return out


def paired(ox, oy, cat, tx=None, ty=None, rng=None):
    """Paired comparison of 'category == cat' between two {object: category} dicts on common objects.
    tx, ty: the tolerant dicts, for the uncut column (objects not truncated under either condition)."""
    keys = sorted(set(ox) & set(oy))
    x = np.array([ox[k] == cat for k in keys], dtype=float)
    y = np.array([oy[k] == cat for k in keys], dtype=float)
    b, c = int(((x == 1) & (y == 0)).sum()), int(((x == 0) & (y == 1)).sum())
    # cluster = image (PNG stem) inside the split
    clusters = collections.defaultdict(lambda: [0.0, 0.0, 0])
    for k, xi, yi in zip(keys, x, y):
        cl = clusters[k[2]]
        cl[0] += xi
        cl[1] += yi
        cl[2] += 1
    arr = np.array(list(clusters.values()))
    idx = rng.integers(0, len(arr), size=(REPS, len(arr)))
    s = arr[idx].sum(axis=1)
    boot = 100 * (s[:, 1] - s[:, 0]) / s[:, 2]
    res = {"n": len(keys), "x": 100 * x.mean(), "y": 100 * y.mean(), "diff": 100 * (y.mean() - x.mean()),
           "ci": tuple(np.percentile(boot, [2.5, 97.5])), "b": b, "c": c, "p": mcnemar_exact(b, c)}
    if tx is not None:
        keep = [k for k in keys if tx[k] != "truncated" and ty[k] != "truncated"]
        if keep and cat != "truncated":
            xu = np.mean([tx[k] == cat for k in keep])
            yu = np.mean([ty[k] == cat for k in keep])
            res["uncut"] = (100 * (yu - xu), len(keep))
    return res


def run_family(cells, specs, rng):
    """specs: list of (label dict, (model_x, probe_x), (model_y, probe_y), split, cat, subsets, box).
    Returns rows with tolerant and strict results and Holm p per parser."""
    rows = []
    for meta, (mx, px), (my, py), split, cat, subsets, box in specs:
        row = dict(meta, split=split, cat=cat)
        tx = objects(cells, mx, px, split, "tolerant", subsets, box)
        ty = objects(cells, my, py, split, "tolerant", subsets, box)
        if not tx or not ty:
            continue
        row["tolerant"] = paired(tx, ty, cat, tx, ty, rng)
        sx = objects(cells, mx, px, split, "strict", subsets, box)
        sy = objects(cells, my, py, split, "strict", subsets, box)
        row["strict"] = paired(sx, sy, cat, rng=rng)
        rows.append(row)
    for parser in ("tolerant", "strict"):
        for r, h in zip(rows, holm([r[parser]["p"] for r in rows])):
            r[parser]["holm"] = h
    return rows


def fp(p):
    return f"{p:.2g}" if p < 0.001 else f"{p:.3f}"


def fmt_row(r, first_cols):
    t, s = r["tolerant"], r["strict"]
    unc = f"{t['uncut'][0]:+.1f} ({t['uncut'][1]})" if "uncut" in t else "-"
    return ("| " + " | ".join(first_cols) + f" | {t['n']} | {t['x']:.1f} -> {t['y']:.1f} | {t['diff']:+.1f} "
            f"[{t['ci'][0]:+.1f}, {t['ci'][1]:+.1f}] | {t['b']} / {t['c']} | {fp(t['p'])} | {fp(t['holm'])} | "
            f"{s['diff']:+.1f} ({fp(s['holm'])}) | {unc} |")


HEAD = ("| n | tolerant x -> y (%) | diff [95% CI] | b / c | p | Holm p | strict diff (Holm p) | "
        "tolerant diff, uncut (n) |")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--out-dir", default=os.path.join(rq3.RESULTS, "rq3"))
    ap.add_argument("--rope-dir", default=os.environ.get("ROPE_DIR"))
    args = ap.parse_args(argv)
    if not args.rope_dir:
        sys.exit("pass --rope-dir or set ROPE_DIR (source harness/env.sh)")
    paths = args.paths or rq3.default_paths()
    cells, chk = rq3.build(rq3.load_rows(paths), rq3.load_rope(args.rope_dir))
    models = set(rq3.models_in(cells))
    rng = np.random.default_rng(0)
    all_subs = [s for s, _ in rq3.SUBSETS]
    sname = rq3.SPLIT_NAME

    fams = {}
    fams["a"] = run_family(cells, [
        ({"comparison": f"{a} -> {b}", "probe": p}, (a, p), (b, p), sp, cat, all_subs, None)
        for a, b in PAIRS if a in models and b in models
        for p in rq3.PROBES for sp in rq3.SPLITS for cat in TEST_CATS], rng)
    fams["b"] = run_family(cells, [
        ({"model": m}, (m, "single"), (m, "default"), sp, cat, all_subs, None)
        for m in rq3.MODELS if m in models for sp in rq3.SPLITS for cat in TEST_CATS], rng)
    fams["c"] = run_family(cells, [
        ({"comparison": f"{a} -> {b}", "probe": p, "order": o}, (a, p), (b, p), sp, "b_eq_a", [o], rq3.B_BOX)
        for a, b in PAIRS if a in models and b in models
        for o in rq3.B_BOX for p in rq3.PROBES for sp in rq3.SPLITS], rng)
    fams["d"] = run_family(cells, [
        ({"model": m, "order": o}, (m, "single"), (m, "default"), sp, "b_eq_a", [o], rq3.B_BOX)
        for m in rq3.MODELS if m in models for o in rq3.B_BOX for sp in rq3.SPLITS], rng)

    print("# RQ3 paired tests: error categories between conditions on the same objects\n")
    print(f"Files ({len(paths)}): " + ", ".join(os.path.basename(p) for p in paths) + "\n")
    print("Categories as in `rq3_table3.py` (tolerant parse primary). Rates are % of the matched objects "
          "(all five subsets pooled) or, for B=A, % of B boxes. diff = y - x in points; CI = paired bootstrap "
          "over images; McNemar = exact, on discordant objects; Holm inside each table and parser. "
          "'uncut' = tolerant diff on objects that neither condition's call cut (no CI or test).\n")
    titles = {"a": "(a) Reasoning version vs non-reasoning version, per probe (x = non-reasoning)",
              "b": "(b) single (x) vs default (y), inside each model",
              "c": "(c) B=A on the odd box B: reasoning vs non-reasoning version (x = non-reasoning)",
              "d": "(d) B=A on the odd box B: single (x) vs default (y), inside each model"}
    lead = {"a": ["comparison", "probe", "split", "category"], "b": ["model", "split", "category"],
            "c": ["comparison", "order", "probe", "split"], "d": ["model", "order", "split"]}
    for f in "abcd":
        print(f"## {titles[f]}\n")
        print("| " + " | ".join(lead[f]) + " " + HEAD)
        print("|" + "---|" * (len(lead[f]) + 8))
        for r in fams[f]:
            cols = {"comparison": r.get("comparison"), "probe": r.get("probe"), "split": sname[r["split"]],
                    "category": rq3.CAT_HEAD[r["cat"]], "model": r.get("model"), "order": r.get("order")}
            print(fmt_row(r, [cols[k] for k in lead[f]]))
        print()

    os.makedirs(args.out_dir, exist_ok=True)
    with open(os.path.join(args.out_dir, "rq3_paired.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["family", "x", "y", "order", "split", "category", "parser", "n", "rate_x", "rate_y", "diff",
                    "ci_lo", "ci_hi", "b", "c", "p", "p_holm", "diff_uncut", "n_uncut"])
        for f, rows in fams.items():
            for r in rows:
                if f in "ac":
                    mx, my = r["comparison"].split(" -> ")
                    x, y = f"{mx}/{r['probe']}", f"{my}/{r['probe']}"
                else:
                    x, y = f"{r['model']}/single", f"{r['model']}/default"
                for parser in ("tolerant", "strict"):
                    t = r[parser]
                    unc = t.get("uncut", ("", ""))
                    w.writerow([f, x, y, r.get("order", "all"), sname[r["split"]], r["cat"], parser, t["n"],
                                round(t["x"], 4), round(t["y"], 4), round(t["diff"], 4), round(t["ci"][0], 4),
                                round(t["ci"][1], 4), t["b"], t["c"], t["p"], t["holm"],
                                round(unc[0], 4) if unc[0] != "" else "", unc[1]])


if __name__ == "__main__":
    main()
