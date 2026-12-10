#!/usr/bin/env python
"""Replace the ADE rows of results/rq3/class_frequency.csv with counts from the full ADE20K index.

The first version of class_frequency.csv took ADE20K counts from the 150-class scene-parsing table, which
covers 46 of the 63 ROPE ADE classes. This script reads the full index of the ADE20K release
ADE20K_2021_17_01 (index_ade20k.pkl, 3,688 classes, objects and parts) and writes the same CSV with every
ADE row replaced; the COCO rows are copied unchanged.

  python analysis/rq3_ade_frequency.py --index <dir>/index_ade20k.pkl \
      --frequency results/rq3/class_frequency.csv > class_frequency_new.csv

index_ade20k.pkl: https://groups.csail.mit.edu/vision/datasets/ADE20K/toolkit/index_ade20k.pkl (linked from
https://github.com/CSAILVision/ADE20K; no sign-in needed; 817,537,016 bytes, SHA-256
3022b39cd73f1d3a963ecb4090f4f504e70468b8100e7a8cf564e9134b9b7081). It is a pickle: it is read with an
unpickler that accepts only the three numpy globals the file uses, so loading it cannot run other code.

Measure (as before): train_images = training images (folder .../training/..., 25,574 images) in which the
class occurs at least once, as an object or as a part; train_instances = its instances in those images.

Matching. An index class matches a ROPE class when one of its comma-separated names equals the ROPE class
(or, if none does, the singular of a plural ROPE class: floors -> floor). A ROPE class takes the union of
the images of all its matches, so an image is counted once. Matches that name a different object are left
out (EXCLUDE); each is printed to stderr.
"""
import argparse
import csv
import pickle
import sys

import numpy as np

ALLOWED = {("numpy.core.multiarray", "_reconstruct"), ("numpy", "ndarray"), ("numpy", "dtype")}

# index classes that list the ROPE name but are another object (or another ROPE class)
EXCLUDE = {
    "pot": {"toilet, can, commode, crapper, pot, potty, stool, throne",  # a toilet
            "pot, flowerpot"},                                             # ROPE's class flowerpot
    "wheel": {"bicycle, bike, wheel, cycle",                               # a bicycle
              "steering wheel, wheel"},                                    # a steering wheel
    "light source": {"light, light source"},                               # ROPE's class light
}


class SafeUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if (module, name) not in ALLOWED:
            raise pickle.UnpicklingError(f"refused global {module}.{name}")
        if (module, name) == ("numpy.core.multiarray", "_reconstruct"):
            from numpy.core import multiarray  # numpy 2 keeps this alias
            return multiarray._reconstruct
        return getattr(np, name)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--index", required=True, help="index_ade20k.pkl of ADE20K_2021_17_01")
    ap.add_argument("--frequency", required=True, help="the current results/rq3/class_frequency.csv")
    args = ap.parse_args(argv)
    with open(args.index, "rb") as f:
        idx = SafeUnpickler(f, encoding="latin1").load()
    names = idx["objectnames"]
    presence = idx["objectPresence"]                       # classes x images, instance counts
    train = np.array(["/training/" in folder for folder in idx["folder"]])
    n_train = int(train.sum())
    synonyms = {}
    for i, n in enumerate(names):
        for s in n.split(","):
            synonyms.setdefault(s.strip().lower(), []).append(i)

    with open(args.frequency) as f:
        rows = list(csv.DictReader(f))
    w = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    for r in rows:
        if r["data_source"] != "ADE":
            w.writerow(r)
            continue
        c = r["class"]
        hits = synonyms.get(c) or (synonyms.get(c[:-1]) if c.endswith("s") else None) or []
        drop = EXCLUDE.get(c, set())
        missing = drop - {names[i] for i in hits}
        if missing:
            sys.exit(f"{c}: excluded names not in the index: {sorted(missing)}")
        for i in hits:
            if names[i] in drop:
                print(f"{c}: left out [{names[i]}]", file=sys.stderr)
        hits = [i for i in hits if names[i] not in drop]
        if not hits:
            sys.exit(f"ADE class {c!r} has no match in the index")
        hits.sort(key=lambda i: -int(((presence[i] > 0) & train).sum()))
        sub = presence[hits][:, train]
        r.update(train_instances=int(sub.sum()), train_images=int((sub.sum(0) > 0).sum()),
                 train_images_total=n_train, matched_name=" | ".join(names[i] for i in hits))
        w.writerow(r)


if __name__ == "__main__":
    main()
