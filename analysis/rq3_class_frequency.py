#!/usr/bin/env python
"""RQ3 frequency covariate: how often each ROPE candidate class occurs in its source dataset's training
annotations. Writes one line per (data source, class) of the four 50-class lists.

  python analysis/rq3_class_frequency.py --coco-instances DIR/annotations/instances_train2017.json \
      --ade150 objectInfo150.csv > results/rq3/class_frequency.csv

COCO: instances and images per category in the official COCO 2017 train annotations
(http://images.cocodataset.org/annotations/annotations_trainval2017.zip; every ROPE COCO class is one of the
80 COCO categories).
ADE20K: training images that contain the class, from objectInfo150.csv of the ADE20K scene-parsing benchmark
(https://github.com/CSAILVision/sceneparsing, master e202229; the file was last changed in 41caa8a). A ROPE
class is matched when its name equals one of the ';'-separated names of a benchmark class. The benchmark has
150 classes, so object parts (arm, leg, handle, rim, ...) and some small objects get no ADE frequency; their
cells stay empty. It gives image counts only, so train_images is the measure shared by both sources.
The full ADE20K index (index_ade20k.pkl, from https://ade20k.csail.mit.edu/ after registration) would cover
every class and give instance counts; it is an open to-do item.
"""
import argparse
import collections
import csv
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "harness"))
from rope_runner.constant import TRAIN_CLASSES, VALIDATION_CLASSES  # noqa: E402


def coco_counts(path):
    with open(path) as f:
        d = json.load(f)
    names = {c["id"]: c["name"].lower() for c in d["categories"]}
    inst, imgs = collections.Counter(), collections.defaultdict(set)
    for a in d["annotations"]:
        n = names[a["category_id"]]
        inst[n] += 1
        imgs[n].add(a["image_id"])
    return inst, {n: len(s) for n, s in imgs.items()}, len(d["images"])


def ade150_counts(path):
    """{name or synonym (lower case): (benchmark class name, training images)}"""
    out = {}
    with open(path) as f:
        for r in csv.DictReader(f):
            for n in r["Name"].split(";"):
                out.setdefault(n.strip().lower(), (r["Name"], int(r["Train"])))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--coco-instances", required=True)
    ap.add_argument("--ade150", required=True, help="objectInfo150.csv of CSAILVision/sceneparsing")
    args = ap.parse_args(argv)
    inst, imgs, n_img = coco_counts(args.coco_instances)
    ade = ade150_counts(args.ade150)
    w = csv.writer(sys.stdout)
    w.writerow(["data_source", "class", "in_seen_list", "in_unseen_list", "train_instances", "train_images",
                "train_images_total", "matched_name"])
    for src in ("COCO", "ADE"):
        seen = {c.lower() for c in TRAIN_CLASSES[src]}
        unseen = {c.lower() for c in VALIDATION_CLASSES[src]}
        for c in sorted(seen | unseen):
            if src == "COCO":
                if c not in inst:
                    sys.exit(f"COCO class {c!r} not found in the annotations")
                row = [inst[c], imgs[c], n_img, c]
            elif c in ade:
                row = ["", ade[c][1], "", ade[c][0]]
            else:
                row = ["", "", "", ""]
            w.writerow([src, c, int(c in seen), int(c in unseen)] + row)


if __name__ == "__main__":
    main()
