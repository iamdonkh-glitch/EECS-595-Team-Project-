"""CPU checks of the budget-sweep options: --budget 0 gets its own key, --max-tokens is
recorded in the variant, --items-from restricts a run to the items of given row keys."""
import json

from rope_runner import run
from conftest import FIXTURE


def _run(out, *extra):
    run.main(["--model", "fake", "--probe", "default", "--split", "validation", "--subset", "AAAAB", "mixed",
              "--data-dir", FIXTURE, "--out", str(out), "--dry-run", "--greedy", "--resume", *extra])


def rows(p):
    return [json.loads(l) for l in open(p)]


def test_budget_zero_is_its_own_variant(tmp_path):
    out = tmp_path / "r.jsonl"
    _run(out, "--limit", "2")
    _run(out, "--limit", "2", "--budget", "0")  # same file: must not be skipped as already done
    rs = rows(out)
    assert len(rs) == 8
    zero = [r for r in rs if r["budget"] == 0]
    assert len(zero) == 4 and all("budget=0" in r["variant"] for r in zero)
    assert all(r["thinking_tokens"] == [0] and r["forced_close"] == [True] for r in zero)
    assert all(all(r["correct_flags"]) for r in zero)  # the fake model still answers gold


def test_max_tokens_in_variant(tmp_path):
    out = tmp_path / "r.jsonl"
    _run(out, "--limit", "1", "--max-tokens", "30000")
    assert all("max_tokens=30000" in r["variant"] for r in rows(out))


def test_items_from_keys(tmp_path):
    first = tmp_path / "a.jsonl"
    _run(first, "--limit", "3")
    picked = [r["key"] for r in rows(first) if r["subset"] == "mixed"][1:]
    keys = tmp_path / "keys.txt"
    keys.write_text("\n".join(picked) + "\n")
    out = tmp_path / "b.jsonl"
    _run(out, "--items-from", str(keys), "--max-tokens", "30000")
    got = rows(out)
    want = {k.split("|", 3)[3] for k in picked}  # split|subset|entry_idx|image_id
    assert {r["key"].split("|", 3)[3] for r in got} == want
    # rows of a run file work as the key list too
    out2 = tmp_path / "c.jsonl"
    _run(out2, "--items-from", str(first))
    assert len(rows(out2)) == len(rows(first))


def test_temperature_override():
    from rope_runner.models import sampling_dict
    cfg = {"sampling": {"temperature": 1.0, "top_p": 0.95, "top_k": 20}}
    assert sampling_dict(cfg, False, 3, 0.7) == {"mode": "recommended", "temperature": 0.7, "top_p": 0.95, "top_k": 20, "seed": 3}
    assert sampling_dict(cfg, True, 3, 0.7)["temperature"] == 0.0  # greedy wins; run.py refuses the pair


def test_temperature_in_variant_and_not_with_greedy(tmp_path):
    import pytest
    out = tmp_path / "t.jsonl"
    run.main(["--model", "fake", "--probe", "default", "--split", "validation", "--subset", "AAAAB",
              "--data-dir", FIXTURE, "--out", str(out), "--dry-run", "--limit", "1", "--seed", "2", "--temperature", "0.7"])
    assert all("temperature=0.7" in r["variant"] and "seed=2" in r["variant"] for r in rows(out))
    with pytest.raises(SystemExit):
        _run(tmp_path / "u.jsonl", "--limit", "1", "--temperature", "0.7")
