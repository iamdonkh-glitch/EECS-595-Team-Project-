"""RQ2 finer direction 2: the RQ1 Default calls cut at 8,192 tokens (read-only).

Part 1 (all cut calls): does the trace end in a loop? Two tests on the trace's tail:
  verbatim loop  the last 200 characters occur at least twice more in the 4,000 characters before them;
  repetitive     the last 3,000 characters compress (zlib, level 9) to under 16% of their size.
Long traces that finished on their own (over 2,000 thinking tokens) are the reference.
Part 2 (rerun sample, if given): 20 random cut calls per model and split redone with
--max-tokens 24576 (3x). The rerun is a fresh greedy generation on another GPU type, and greedy
text is not identical across GPUs, so a rerun that ends before 8,192 tokens took a different path
rather than using the extra tokens. Reports, per model, reruns that end before 8,192 tokens, between
8,192 and 24,576, or are cut again; per-object accuracy; and B accuracy and B = A on Adversarial items.

Usage: python analysis/cut_calls.py --rq1 RQ1_DEFAULT_FILES... [--rerun FINER2S_FILES...] > cut_calls.md
"""
import argparse
import json
import os
import zlib
from collections import Counter, defaultdict

NAMES = {"mimo-sft-2508": "MiMo-VL-7B-SFT", "mimo-rl-2508": "MiMo-VL-7B-RL", "qwen3vl-8b-thinking": "Qwen3-VL-8B-Thinking"}


def verbatim_loop(t, tail=200, window=4000, k=2):
    t = t.rstrip()
    if len(t) < tail * (k + 1):
        return False
    return t[-window:-tail].count(t[-tail:]) >= k


def repetitive(t, cut=0.16):
    b = t[-3000:].encode()
    return bool(b) and len(zlib.compress(b, 9)) / len(b) < cut


def rows(paths):
    for p in paths:
        for line in open(p):
            r = json.loads(line)
            if r["probe"] == "default":
                yield r


def pct(a, n):
    return f"{100 * a / n:.1f}" if n else "–"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rq1", nargs="+", required=True)
    ap.add_argument("--rerun", nargs="*", default=[])
    args = ap.parse_args()
    print("# RQ2 finer direction 2: calls cut at 8,192 tokens\n")
    print("## 1. Do cut traces end in a loop? (RQ1 Default runs)\n")
    print("Verbatim loop: the last 200 characters occur at least twice more in the 4,000 before them. "
          "Repetitive: the last 3,000 characters compress to under 16%. Reference: traces that finished on their own after more than 2,000 thinking tokens.\n")
    print("| model | traces | n | verbatim loop % | repetitive % | either % |")
    print("|---|---|---|---|---|---|")
    stat = defaultdict(Counter)
    rq1 = {}
    for r in rows(args.rq1):
        rq1[(r["model"], r["key"].split("|", 3)[3])] = r  # same item, per model
        tr = r["trace_text"][0] or ""
        if r["finish_reason"][0] == "length":
            g = "cut at 8,192"
        elif r["thinking_tokens"][0] > 2000:
            g = "finished, >2,000 tokens"
        else:
            continue
        s = stat[(r["model"], g)]
        v, rep = verbatim_loop(tr), repetitive(tr)
        s["n"] += 1; s["v"] += v; s["r"] += rep; s["e"] += v or rep
    for m in NAMES:
        for g in ("cut at 8,192", "finished, >2,000 tokens"):
            s = stat.get((m, g))
            if s:
                print(f"| {NAMES[m]} | {g} | {s['n']} | {pct(s['v'], s['n'])} | {pct(s['r'], s['n'])} | {pct(s['e'], s['n'])} |")
    if not args.rerun:
        return
    print("\n## 2. Rerun of a sample with max_tokens 24,576\n")
    print("20 random cut calls per model and split (seed: model and split), greedy, L40S. Ends before 8,192 = the fresh "
          "generation took another path (GPU nondeterminism); 8,192-24,576 = it used the extra tokens; cut again = still "
          "running at 24,576. Accuracy counts objects of calls cut again as wrong. Loop status is that of the RQ1 trace.\n")
    print("| model | n | ends < 8,192 | ends 8,192–24,576 | cut again | cut again, RQ1 trace looped | per-object acc. % | Adversarial n | B acc. % | B = A % |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    by = defaultdict(list)
    for r in rows(args.rerun):
        by[r["model"]].append(r)
    for m in NAMES:
        rr = by.get(m)
        if not rr:
            continue
        early = late = again = again_loop = ok = nobj = 0
        adv = b_ok = b_a = 0
        for r in rr:
            done = r["finish_reason"][0] != "length"
            old = rq1.get((r["model"], r["key"].split("|", 3)[3]))
            looped = bool(old) and (verbatim_loop(old["trace_text"][0] or "") or repetitive(old["trace_text"][0] or ""))
            if not done:
                again += 1; again_loop += looped
            elif r["thinking_tokens"][0] < 8192:
                early += 1
            else:
                late += 1
            ok += sum(bool(f) and done for f in r["tolerant_correct_flags"]); nobj += len(r["tolerant_correct_flags"])
            if r["subset"] in ("AAAAB", "BAAAA"):
                k = 5 if r["subset"] == "AAAAB" else 1
                pos = r["obj_indices"].index(k)
                a_cls = r["all_gold_labels"][1 if k == 1 else 0]
                adv += 1
                b_ok += bool(r["tolerant_correct_flags"][pos]) and done
                b_a += done and r["tolerant_labels"][pos] == a_cls
        print(f"| {NAMES[m]} | {len(rr)} | {early} | {late} | {again} | {again_loop}/{again} | {pct(ok, nobj)} | {adv} | {pct(b_ok, adv)} | {pct(b_a, adv)} |")


if __name__ == "__main__":
    main()
