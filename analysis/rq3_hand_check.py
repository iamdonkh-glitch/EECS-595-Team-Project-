#!/usr/bin/env python
"""RQ3 finer direction 4: read 100 errors by hand and estimate how often the gold label itself is
wrong or ambiguous.

Two steps:

  sample     Draw 100 distinct objects from the label-bearing errors (B=A, borrowed, in-image, invented;
             tolerant parse, all four models, both probes, both splits), with the number per category
             proportional to the pool (largest remainder), seed 0. An object is a box of one picture
             (split, PNG stem, box coordinates), so the AAAAB and BAAAA versions of a box, or the same box
             answered wrongly by several models, are one object. For each object one error instance is
             shown (the first drawn); the other wrong answers to the same object are listed as context.
             Writes, to --review-dir (outside the repository, since it holds ROPE images):
               images/NNN.png   the picture with the target box outlined, a zoomed crop and the labels
               review.csv       one line per object; the reader fills verdict, model_label_ok and note
               review.md        all items with their image, for reading in a Markdown preview
             and the sample definition (no images) to --sample-out.
  summarize  Read the filled review.csv and print the share of each verdict with Wilson 95% intervals,
             overall and per category.

  python analysis/rq3_hand_check.py sample --review-dir DIR --sample-out results/rq3/hand_check_sample.jsonl \
      [--rope-dir DIR] [jsonl ...]
  python analysis/rq3_hand_check.py summarize DIR/review.csv > results/rq3/hand_check_summary.md

Needs numpy and matplotlib (sample step only); the team venv has no matplotlib.

Verdicts (column verdict):
  gold_ok      the gold label is a correct, clear name for the boxed object; the model is wrong
  gold_wrong   the gold label is wrong for the boxed object
  ambiguous    the gold label and another name (often the model's) are both reasonable, or the box does
               not single out one object
  unsure       cannot tell from the image
model_label_ok: y if the model's label is also an acceptable name for the boxed object, else n.
"""
import argparse
import collections
import csv
import importlib.util
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rq3_table3", os.path.join(HERE, "rq3_table3.py"))
rq3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rq3)

LABEL_CATS = ["b_eq_a", "borrowed", "in_image", "invented"]
N_SAMPLE = 100
VERDICTS = ["gold_ok", "gold_wrong", "ambiguous", "unsure"]


def load_entries(rope_dir):
    out = {}
    for split in rq3.SPLITS:
        for sub, fn in rq3.JSON_FILES.items():
            with open(os.path.join(rope_dir, split, fn)) as f:
                for i, e in enumerate(json.load(f)):
                    out[(split, sub, i)] = e
    return out


def error_instances(rows, rope):
    """Every tolerant label-bearing error: dicts with the row fields needed to show it."""
    cells, _ = rq3.build(rows, rope)
    by_key = {(r["model"], r["probe"], r["split"], r["subset"], r["entry_idx"], r["image_id"]): r for r in rows}
    out = []
    for (model, probe, split, sub, parser), cell in cells.items():
        if parser != "tolerant":
            continue
        for (idx, img), cats in cell.items():
            r = by_key[(model, probe, split, sub, idx, img)]
            for k, cat in enumerate(cats, 1):
                if cat in LABEL_CATS:
                    out.append({"model": model, "probe": probe, "split": split, "subset": sub, "entry_idx": idx,
                                "image_id": img, "box": k, "category": cat,
                                "label": r["tolerant_labels"][k - 1], "gold": r["all_gold_labels"][k - 1]})
    out.sort(key=lambda d: (d["model"], d["probe"], d["split"], d["subset"], d["entry_idx"], d["box"]))
    return out


def object_id(inst, entries):
    b = entries[(inst["split"], inst["subset"], inst["entry_idx"])]["objects"][inst["box"] - 1]["bndbox"]
    return (inst["split"], inst["image_id"], int(b["xmin"]), int(b["ymin"]), int(b["xmax"]), int(b["ymax"]))


def quotas(pool_sizes, n):
    total = sum(pool_sizes.values())
    raw = {c: n * s / total for c, s in pool_sizes.items()}
    q = {c: int(math.floor(v)) for c, v in raw.items()}
    for c in sorted(raw, key=lambda c: raw[c] - q[c], reverse=True)[: n - sum(q.values())]:
        q[c] += 1
    return q


def render(item, entry, path_in, path_out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    from PIL import Image
    img = Image.open(path_in).convert("RGB")
    b = entry["objects"][item["box"] - 1]["bndbox"]
    w, h = img.size
    # ROPE's box coordinates are in the frame of entry["size"]. A bbox PNG is that image scaled by
    # s = PNG width / width, with a strip of (PNG height - height * s) rows added on top for the obj
    # tags. Checked on 300 random entries: this puts a red ROPE edge under 96% of the box bottoms,
    # against 60% for scaling each axis separately.
    s = w / int(entry["size"]["width"])
    pad = h - int(entry["size"]["height"]) * s
    x0, x1 = (min(w - 1, max(0, round(int(b[k]) * s))) for k in ("xmin", "xmax"))
    y0, y1 = (min(h - 1, max(0, round(pad + int(b[k]) * s))) for k in ("ymin", "ymax"))
    x1, y1 = max(x1, x0 + 1), max(y1, y0 + 1)
    mx, my = max(20, (x1 - x0) // 2), max(20, (y1 - y0) // 2)
    crop = img.crop((max(0, x0 - mx), max(0, y0 - my), min(w, x1 + mx), min(h, y1 + my)))
    fig = plt.figure(figsize=(14, 8.6))
    ax1 = fig.add_axes([0.01, 0.34, 0.60, 0.59])
    ax2 = fig.add_axes([0.63, 0.34, 0.36, 0.59])
    ax1.imshow(img)
    ax1.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, edgecolor="yellow", linewidth=3.5))
    ax1.set_title(f"item {item['item']:03d}: box {item['box']} (yellow outline; red numbers are drawn by ROPE)",
                  fontsize=11)
    ax2.imshow(crop)
    cx0, cy0 = max(0, x0 - mx), max(0, y0 - my)
    ax2.add_patch(Rectangle((x0 - cx0, y0 - cy0), x1 - x0, y1 - y0, fill=False, edgecolor="yellow", linewidth=2.5))
    ax2.set_title("zoom on the box", fontsize=11)
    for ax in (ax1, ax2):
        ax.axis("off")
    import textwrap
    others = ", ".join(f"{j}: {g}" for j, g in enumerate(item["all_gold"], 1))
    oset = ", ".join(item["object_set"][:30]) + (" ..." if len(item["object_set"]) > 30 else "")
    lines = [f"GOLD label of box {item['box']}:  {item['gold']}",
             f"MODEL label (judged):  {item['label']}   [{item['model']}, {item['probe']}; category: {item['category']}]",
             f"Other wrong answers to this box: {item['other_answers'] or 'none'}",
             f"Gold labels of the five boxes: {others}",
             f"Also annotated in the image (ROPE object_set): {oset}"]
    text = "\n".join(textwrap.fill(s, width=150, subsequent_indent="    ") for s in lines)
    fig.text(0.01, 0.015, text, fontsize=10, family="monospace", va="bottom")
    fig.savefig(path_out, dpi=90)
    plt.close(fig)


def cmd_sample(args):
    if not args.rope_dir:
        sys.exit("pass --rope-dir or set ROPE_DIR")
    sys.path.insert(0, os.path.join(rq3.ROOT, "harness"))
    from rope_runner.data import image_path
    paths = args.paths or rq3.default_paths()
    rows = rq3.load_rows(paths)
    rope = rq3.load_rope(args.rope_dir)
    entries = load_entries(args.rope_dir)
    inst = error_instances(rows, rope)
    # every wrong answer to each object, for context
    answers = collections.defaultdict(list)
    for d in inst:
        answers[object_id(d, entries)].append(d)
    pool = collections.Counter(d["category"] for d in inst)
    q = quotas(pool, N_SAMPLE)
    import numpy as np
    rng = np.random.default_rng(0)
    order = rng.permutation(len(inst))
    taken, picked, left = set(), [], dict(q)
    for i in order:
        d = inst[i]
        oid = object_id(d, entries)
        if left[d["category"]] == 0 or oid in taken:
            continue
        taken.add(oid)
        left[d["category"]] -= 1
        picked.append((d, oid))
        if not any(left.values()):
            break
    os.makedirs(os.path.join(args.review_dir, "images"), exist_ok=True)
    items = []
    for n, (d, oid) in enumerate(picked, 1):
        e = entries[(d["split"], d["subset"], d["entry_idx"])]
        by_label = collections.defaultdict(list)
        for a in answers[oid]:
            if a is not d:
                by_label[a["label"]].append(a["model"])
        other = [f"{lab}: {len(ms)} answer{'s' if len(ms) > 1 else ''} ({', '.join(sorted(set(ms)))})"
                 for lab, ms in sorted(by_label.items(), key=lambda kv: -len(kv[1]))]
        item = dict(d, item=n, all_gold=[o["name"].lower() for o in e["objects"]],
                    object_set=sorted(x.lower() for x in e["object_set"]), other_answers="; ".join(other),
                    n_wrong_answers=len(answers[oid]))
        src = image_path(args.rope_dir, e)
        render(item, e, src, os.path.join(args.review_dir, "images", f"{n:03d}.png"))
        items.append(item)
    with open(args.sample_out, "w") as f:
        for it in items:
            f.write(json.dumps({k: it[k] for k in ("item", "split", "subset", "entry_idx", "image_id", "box",
                                                    "model", "probe", "category", "gold", "label",
                                                    "n_wrong_answers")}) + "\n")
    with open(os.path.join(args.review_dir, "review.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["item", "image", "split", "subset", "entry_idx", "image_id", "box", "gold", "model_label",
                    "model", "probe", "category", "verdict", "model_label_ok", "note"])
        for it in items:
            w.writerow([it["item"], f"images/{it['item']:03d}.png", rq3.SPLIT_NAME[it["split"]], it["subset"],
                        it["entry_idx"], it["image_id"], it["box"], it["gold"], it["label"], it["model"],
                        it["probe"], it["category"], "", "", ""])
    with open(os.path.join(args.review_dir, "review.md"), "w") as f:
        f.write("# Hand check of 100 errors\n\nFill `verdict` (gold_ok / gold_wrong / ambiguous / unsure), "
                "`model_label_ok` (y / n) and `note` in review.csv.\n\n")
        for it in items:
            f.write(f"## {it['item']:03d}: gold `{it['gold']}`, model `{it['label']}` ({it['category']})\n\n"
                    f"![item {it['item']:03d}](images/{it['item']:03d}.png)\n\n")
    print(f"pool of label-bearing errors: {dict(pool)}; quotas: {q}; drawn: {len(items)}")
    print(f"wrote {args.review_dir}/images/*.png, review.csv, review.md and {args.sample_out}")


def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def cmd_summarize(args):
    rows = list(csv.DictReader(open(args.review_csv)))
    bad = [r["item"] for r in rows if r["verdict"].strip() not in VERDICTS]
    if bad:
        sys.exit(f"items without a valid verdict ({', '.join(VERDICTS)}): {', '.join(bad)}")
    groups = [("all", rows)] + [(c, [r for r in rows if r["category"] == c]) for c in LABEL_CATS]
    print("# Hand check of label-bearing errors\n")
    print("Share of sampled objects per verdict, with Wilson 95% intervals. 'wrong or ambiguous' = "
          "gold_wrong + ambiguous.\n")
    print("| group | n | " + " | ".join(VERDICTS) + " | wrong or ambiguous | model label also ok |")
    print("|---|---|" + "---|" * (len(VERDICTS) + 2))
    for name, rs in groups:
        n = len(rs)
        if not n:
            continue
        cells = []
        for v in VERDICTS + ["_wa"]:
            k = sum(r["verdict"].strip() in (("gold_wrong", "ambiguous") if v == "_wa" else (v,)) for r in rs)
            lo, hi = wilson(k, n)
            cells.append(f"{k} ({100 * k / n:.0f}%; {100 * lo:.0f}-{100 * hi:.0f})")
        k = sum(r["model_label_ok"].strip().lower() == "y" for r in rs)
        lo, hi = wilson(k, n)
        cells.append(f"{k} ({100 * k / n:.0f}%; {100 * lo:.0f}-{100 * hi:.0f})")
        print(f"| {name} | {n} | " + " | ".join(cells) + " |")
    print()
    print("Verdict x model_label_ok:\n")
    print("| verdict | model label also ok | model label not ok |")
    print("|---|---|---|")
    for v in VERDICTS:
        y = sum(r["verdict"].strip() == v and r["model_label_ok"].strip().lower() == "y" for r in rows)
        nn = sum(r["verdict"].strip() == v and r["model_label_ok"].strip().lower() != "y" for r in rows)
        print(f"| {v} | {y} | {nn} |")
    bad_y = [r["item"] for r in rows if r["verdict"].strip() == "gold_ok" and r["model_label_ok"].strip().lower() == "y"]
    if bad_y:
        print(f"\nWarning: gold_ok with model_label_ok = y (not allowed by the definitions): items {', '.join(bad_y)}")
    # reasons recorded by the reader (note tags) and by the recoding step
    tags = [("occluded", lambda r: "occluded" in r["note"].lower()),
            ("two objects in box", lambda r: "two objects" in r["note"].lower()),
            ("related object, recoded to ambiguous", lambda r: bool(r.get("recoded", "").strip()))]
    print("\nReasons (an item can have more than one):\n")
    print("| reason | items | verdicts |")
    print("|---|---|---|")
    for name, f in tags:
        its = [r for r in rows if f(r)]
        vs = collections.Counter(r["verdict"].strip() for r in its)
        print(f"| {name} | {len(its)} | " + ", ".join(f"{v} {c}" for v, c in sorted(vs.items())) + " |")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sample")
    s.add_argument("paths", nargs="*")
    s.add_argument("--review-dir", required=True)
    s.add_argument("--sample-out", required=True)
    s.add_argument("--rope-dir", default=os.environ.get("ROPE_DIR"))
    m = sub.add_parser("summarize")
    m.add_argument("review_csv")
    args = ap.parse_args(argv)
    (cmd_sample if args.cmd == "sample" else cmd_summarize)(args)


if __name__ == "__main__":
    main()
