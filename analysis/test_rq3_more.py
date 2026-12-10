"""CPU tests for the helpers of analysis/rq3_paired.py, rq3_figure3.py and rq3_hand_check.py."""
import importlib.util
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


paired = load("rq3_paired")
fig3 = load("rq3_figure3")
hand = load("rq3_hand_check")


def test_holm_and_mcnemar():
    assert paired.holm([0.01, 0.04, 0.03]) == [0.03, 0.06, 0.06]
    assert paired.mcnemar_exact(0, 0) == 1.0
    assert abs(paired.mcnemar_exact(0, 6) - 2 / 64) < 1e-12


def test_paired_counts_and_uncut():
    ox = {("mixed", 0, "img0", k): c for k, c in enumerate(["borrowed", "correct", "truncated", "in_image"], 1)}
    oy = {("mixed", 0, "img0", k): c for k, c in enumerate(["correct", "borrowed", "borrowed", "in_image"], 1)}
    r = paired.paired(ox, oy, "borrowed", ox, oy, np.random.default_rng(0))
    assert (r["b"], r["c"], r["n"]) == (1, 2, 4)
    assert abs(r["diff"] - 25.0) < 1e-9          # 1/4 -> 2/4
    assert r["uncut"] == (0.0, 3)                 # box 3 is cut under x: 1/3 -> 1/3


def test_geometry_and_gap():
    entry = {"size": {"width": "100", "height": "50"},
             "objects": [{"bndbox": {"xmin": 0, "ymin": 0, "xmax": 50, "ymax": 50}},
                         {"bndbox": {"xmin": 60, "ymin": 0, "xmax": 70, "ymax": 10}},
                         {"bndbox": {"xmin": 45, "ymin": 20, "xmax": 55, "ymax": 30}},
                         {"bndbox": {"xmin": 90, "ymin": 40, "xmax": 100, "ymax": 50}},
                         {"bndbox": {"xmin": 0, "ymin": 0, "xmax": 10, "ymax": 10}}]}
    geo, boxes, diag = fig3.geometry(entry)
    assert [g["rank"] for g in geo] == [1, 2, 2, 2, 2]     # ties share the lower rank
    assert abs(geo[0]["size"] - 0.5) < 1e-12
    assert abs(geo[2]["centre"]) < 1e-12                    # box 3 is centred
    assert abs(diag - math.hypot(100, 50)) < 1e-12
    assert fig3.rect_gap(boxes[0], boxes[2]) == 0.0         # overlap
    assert fig3.rect_gap(boxes[0], boxes[1]) == 10.0        # 10 px apart horizontally


def test_quotas_and_wilson():
    q = hand.quotas({"a": 20286, "b": 19858, "c": 13742, "d": 1956}, 100)
    assert sum(q.values()) == 100 and q == {"a": 36, "b": 36, "c": 25, "d": 3}
    lo, hi = hand.wilson(0, 100)
    assert lo == 0.0 and abs(hi - 0.037) < 0.001
