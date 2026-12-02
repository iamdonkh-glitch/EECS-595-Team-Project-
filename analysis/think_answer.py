"""RQ2 think-answer consistency on Adversarial items (read-only).

For each Adversarial row of the default probe (one call per image), read from the reasoning trace
the class it gives the odd object B (box 5 in AAAAB, box 1 in BAAAA) and compare it with the final
answer for B.

Reading rule (automatic; its accuracy is measured by the hand check):
  1. A *mention* of B is "obj5" / "object 5" / "Obj.5", "box 5" / "red box 5", "fifth box" /
     "fifth red box" / "5th object", or a list item starting "5." / "5)" (with 1 / first for
     BAAAA). Ranges such as "obj1 to obj5" are not mentions.
  2. Its *window* runs from the mention to the end of the line or to the next mention of any box,
     at most 300 characters.
  3. The window's reading is the LAST candidate class named in it (case-insensitive, plural "s"/"es"
     allowed, longest name first so "dining table" wins over "table"). A window with no candidate
     class gives no reading.
  4. The trace's *final* reading of B is the reading of the last mention that has one; its *first*
     reading is that of the first. No mention with a reading = "never names B".

Groups per B object (answer = tolerant parse; a call cut at the token limit has an empty answer and
counts as wrong, as everywhere else):
  answer right: trace right | trace wrong (the answer corrects the trace) | never names
  answer wrong: trace right, answer wrong | trace wrong, answer wrong | never names
  cut, no answer: the call hit the token limit inside its reasoning (kept apart; not sampled)
Revisions: first reading A and final reading B (the trace corrects itself), first B and final A (it
talks itself into A).

Usage:
  python analysis/think_answer.py [--out-dir DIR] [--sample N] [--seed S] file.jsonl [...] > table2.md
Writes DIR/think_answer_rows.jsonl (one line per B object) and, with --sample, DIR/hand_check.csv,
DIR/hand_check.html and DIR/hand_check_items.json (N items stratified by model and group, for the
hand check; the JSON feeds the hand-check page).
"""
import argparse
import csv
import html
import json
import os
import random
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "harness"))
from rope_runner.data import candidates  # noqa: E402

ORD = {1: "first|1st", 2: "second|2nd", 3: "third|3rd", 4: "fourth|4th", 5: "fifth|5th"}
WINDOW = 300


def mention_re(k):
    return re.compile(
        rf"\bobj(?:ect)?\s*\.?\s*#?\s*{k}\b"
        rf"|\b(?:red\s+)?(?:bounding\s+)?box\s*(?:#|no\.?\s*|number\s*)?{k}\b"
        rf"|\b(?:{ORD[k]})\s+(?:red\s+)?(?:bounding\s+)?(?:box|object)\b"
        rf"|(?m:^[ \t]*(?:[-*][ \t]*)?{k}[.)][ \t])",
        re.I)


MENTION = {k: mention_re(k) for k in range(1, 6)}
RANGE_BEFORE = re.compile(r"(?:\bto|through|-|–|\band)\s*$", re.I)
RANGE_AFTER = re.compile(r"^\s*(?:to|through|-|–)\s*(?:obj|box|\d)", re.I)


def mentions(trace, k):
    """Start/end offsets of the mentions of box k, ranges left out."""
    out = []
    for m in MENTION[k].finditer(trace):
        s, e = m.span()
        if RANGE_BEFORE.search(trace[max(0, s - 10):s]) or RANGE_AFTER.match(trace[e:e + 12]):
            continue
        out.append((s, e))
    return out


_class_res = {}


def class_re(cands):
    key = tuple(cands)
    if key not in _class_res:
        names = sorted(cands, key=len, reverse=True)
        alts = "|".join(r"\s+".join(map(re.escape, c.split())) + r"(?:e?s)?" for c in names)
        _class_res[key] = re.compile(rf"\b(?:{alts})\b", re.I)
    return _class_res[key]


def to_class(text, cands):
    t = " ".join(text.lower().split())
    for c in sorted(cands, key=len, reverse=True):
        if t == c or t in (c + "s", c + "es"):
            return c
    return t


def read_b(trace, k, cands):
    """(first reading, final reading, number of B mentions, readings with their windows)."""
    cre = class_re(cands)
    every = sorted(sp for j in range(1, 6) for sp in mentions(trace, j))
    readings = []
    for s, e in mentions(trace, k):
        nxt = [a for a, _ in every if a >= e]
        end = min([trace.find("\n", e) if trace.find("\n", e) >= 0 else len(trace), e + WINDOW] + nxt[:1])
        window = trace[e:end]
        found = [to_class(m.group(0), cands) for m in cre.finditer(window)]
        if found:
            readings.append((found[-1], trace[s:end]))
    first = readings[0][0] if readings else None
    final = readings[-1][0] if readings else None
    return first, final, len(mentions(trace, k)), readings


def group(answer_ok, trace_cls, gold, cut=False):
    if cut:
        return "cut, no answer"
    if trace_cls is None:
        return "never names"
    t_ok = trace_cls == gold
    if answer_ok:
        return "trace right" if t_ok else "trace wrong, answer right"
    return "trace right, answer wrong" if t_ok else "trace wrong, answer wrong"


GROUPS = ["trace right", "trace wrong, answer right", "trace right, answer wrong",
          "trace wrong, answer wrong", "never names", "cut, no answer"]


def b_rows(path):
    for line in open(path):
        r = json.loads(line)
        if r["subset"] not in ("AAAAB", "BAAAA") or r["probe"] != "default":
            continue
        k = 5 if r["subset"] == "AAAAB" else 1
        pos = r["obj_indices"].index(k)
        gold5 = r["all_gold_labels"]
        a_cls = gold5[1] if k == 1 else gold5[0]
        cut = r["finish_reason"][0] == "length"
        ans = None if cut else r["tolerant_labels"][pos]
        ans_ok = bool(r["tolerant_correct_flags"][pos]) and not cut
        cands = candidates(r["split"], r["data_source"])
        trace = r["trace_text"][0] or ""
        first, final, n_m, readings = read_b(trace, k, cands)
        yield {
            "key": r["key"], "model": r["model"], "split": r["split"], "order": r["subset"],
            "data_source": r["data_source"],
            "budget": r.get("budget"), "forced_close": r["forced_close"][0], "cut": cut,
            "b_box": k, "gold_b": gold5[k - 1], "a_class": a_cls, "answer_b": ans, "answer_ok": ans_ok,
            "answer_is_a": ans == a_cls, "trace_first": first, "trace_final": final, "b_mentions": n_m,
            "group": group(ans_ok, final, gold5[k - 1], cut),
            "revised_a_to_b": first == a_cls and final == gold5[k - 1],
            "revised_b_to_a": first == gold5[k - 1] and final == a_cls,
            "thinking_tokens": r["thinking_tokens"][0],
            "snippets": [w for _, w in readings][-4:], "trace": trace, "answer_text": r["stripped_answer"][0],
        }


def pct(a, b):
    return f"{100 * a / b:.1f}" if b else "-"


def table(rows, by):
    cells = defaultdict(list)
    for r in rows:
        cells[tuple(r[x] for x in by)].append(r)
    lines = ["| " + " | ".join(by) + " | n B | answer right | " + " | ".join(GROUPS)
             + " | B=A answers | of those, trace final = B | revised A→B | revised B→A | trace final = answer |",
             "|" + "---|" * (len(by) + 2 + len(GROUPS) + 5)]
    for key in sorted(cells):
        rs = cells[key]
        n = len(rs)
        g = Counter(r["group"] for r in rs)
        ba = [r for r in rs if r["answer_is_a"]]
        lines.append("| " + " | ".join(str(x) for x in key) + f" | {n} | {pct(sum(r['answer_ok'] for r in rs), n)}% | "
                     + " | ".join(f"{g[x]} ({pct(g[x], n)}%)" for x in GROUPS)
                     + f" | {len(ba)} | {sum(r['trace_final'] == r['gold_b'] for r in ba)} | "
                     + f"{sum(r['revised_a_to_b'] for r in rs)} | {sum(r['revised_b_to_a'] for r in rs)} | "
                     + agree_cell(rs) + " |")
    return "\n".join(lines)


def agree_cell(rs):
    """Indirect check of the reading rule: the trace's final reading equals the answer, over B objects
    where both exist. Not a substitute for a hand check: answers usually echo the trace."""
    both = [r for r in rs if r["trace_final"] and r["answer_b"]]
    return f"{sum(r['trace_final'] == r['answer_b'] for r in both)}/{len(both)} ({pct(sum(r['trace_final'] == r['answer_b'] for r in both), len(both))}%)"


def sample(rows, n, seed):
    """n items stratified by model and group, as even as the strata allow."""
    rng = random.Random(seed)
    strata = defaultdict(list)
    for r in rows:
        if not r["cut"]:  # a cut call has no answer to compare with
            strata[(r["model"], r["group"])].append(r)
    for v in strata.values():
        rng.shuffle(v)
    picked, keys = [], sorted(strata)
    while len(picked) < n and any(strata[k] for k in keys):
        for k in keys:
            if strata[k] and len(picked) < n:
                picked.append(strata[k].pop())
    rng.shuffle(picked)
    return picked


def write_hand_check(picked, out_dir):
    cols = ["item", "key", "model", "order", "gold_b", "a_class", "answer_b", "auto_trace_final", "auto_group",
            "HAND_trace_final (class, or none)", "HAND_auto_right (y/n)", "HAND_note"]
    with open(os.path.join(out_dir, "hand_check.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for i, r in enumerate(picked, 1):
            w.writerow([i, r["key"], r["model"], r["order"], r["gold_b"], r["a_class"], r["answer_b"],
                        r["trace_final"], r["group"], "", "", ""])
    parts = ["<!doctype html><meta charset='utf-8'><title>Think-answer hand check</title>",
             "<style>body{font:14px/1.45 system-ui,sans-serif;max-width:60rem;margin:auto;padding:1rem}"
             "pre{white-space:pre-wrap;background:#f6f6f6;padding:.6rem;max-height:28rem;overflow:auto}"
             "mark{background:#ffe58a}.meta{color:#444}h2{margin-top:2.5rem}</style>",
             "<h1>Think-answer hand check</h1><p>For each item, read the trace and write in hand_check.csv "
             "the class the trace finally gives box B (or <i>none</i>), and whether the automatic reading is right.</p>"]
    for i, r in enumerate(picked, 1):
        k = r["b_box"]
        tr = html.escape(r["trace"])
        tr = MENTION[k].sub(lambda m: f"<mark>{m.group(0)}</mark>", tr)
        parts.append(f"<h2 id='i{i}'>Item {i}: box {k} ({r['order']}), {html.escape(r['model'])}</h2>"
                     f"<p class='meta'>gold B = <b>{html.escape(r['gold_b'])}</b>, A = {html.escape(r['a_class'])}; "
                     f"answer for B = <b>{html.escape(str(r['answer_b']))}</b>; automatic trace reading = "
                     f"<b>{html.escape(str(r['trace_final']))}</b> ({r['group']})<br><code>{html.escape(r['key'])}</code></p>"
                     f"<pre>{tr}</pre><p class='meta'>Answer: {html.escape(r['answer_text'][:300])}</p>")
    with open(os.path.join(out_dir, "hand_check.html"), "w") as f:
        f.write("\n".join(parts))
    items = [{"i": i, "key": r["key"], "model": r["model"], "split": r["split"], "order": r["order"],
              "box": r["b_box"], "cands": sorted(candidates(r["split"], r["data_source"])),
              "auto": r["trace_final"], "group": r["group"], "trace": r["trace"],
              "answer_b": r["answer_b"], "answer_text": r["answer_text"][:400],
              "gold_b": r["gold_b"], "a_class": r["a_class"]} for i, r in enumerate(picked, 1)]
    with open(os.path.join(out_dir, "hand_check_items.json"), "w") as f:
        json.dump(items, f, ensure_ascii=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out-dir", default=None)
    ap.add_argument("--sample", type=int, default=0)
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    rows = [r for p in args.files for r in b_rows(p)]
    print("# Think-answer consistency (Adversarial, B object)\n")
    print(f"Files ({len(args.files)}): " + ", ".join(os.path.basename(p) for p in args.files) + "\n")
    print("Answer = tolerant parse; a cut call is wrong. Groups follow the reading rule in "
          "analysis/think_answer.py; its accuracy comes from the hand check.\n")
    for by in (["model", "budget"], ["model", "budget", "split"], ["model", "budget", "order"]):
        print(table(rows, by) + "\n")
    if args.out_dir:
        os.makedirs(args.out_dir, exist_ok=True)
        with open(os.path.join(args.out_dir, "think_answer_rows.jsonl"), "w") as f:
            for r in rows:
                f.write(json.dumps({k: v for k, v in r.items() if k not in ("trace", "snippets")}) + "\n")
        if args.sample:
            write_hand_check(sample(rows, args.sample, args.seed), args.out_dir)


if __name__ == "__main__":
    main()
