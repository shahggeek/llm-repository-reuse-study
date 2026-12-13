#!/usr/bin/env python3
"""Verify the curated replication candidate without private files."""
import collections
import hashlib
import json
import math
from pathlib import Path

import summarize_southeastcon_paper as statistics

ROOT = Path(__file__).resolve().parents[1]


def load(rel):
    return json.loads((ROOT/rel).read_text())


def same_statistics(actual, expected):
    """Compare exact categorical/integer data and tolerate floating roundoff only."""
    if type(actual) is not type(expected):
        return False
    if isinstance(actual, float):
        return math.isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-12)
    if isinstance(actual, dict):
        return actual.keys() == expected.keys() and all(
            same_statistics(actual[key], expected[key]) for key in actual)
    if isinstance(actual, list):
        return len(actual) == len(expected) and all(
            same_statistics(a, b) for a, b in zip(actual, expected))
    return actual == expected


def main():
    manifest = load("MANIFEST.json")
    paths = {r["path"] for r in manifest["files"]}
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
              if p.is_file() and p.name != "MANIFEST.json" and "__pycache__" not in p.parts}
    assert paths == actual, (paths-actual, actual-paths)
    for row in manifest["files"]:
        assert hashlib.sha256((ROOT/row["path"]).read_bytes()).hexdigest() == row["sha256"], row["path"]
    files = sorted((ROOT/"data/generated-trajectories/southeastcon-replication").glob("*/record.json"))
    assert len(files) == 72
    correct = {}
    for f in files:
        r = json.loads(f.read_text())
        assert r["benchmark_commit"] == manifest["benchmark_commit"]
        for t in r["turns"]:
            assert hashlib.sha256(t["extracted_code"].encode()).hexdigest() == t["extracted_code_sha256"]
            assert [x["test_turn"] for x in t["tests"]] == list(range(1, t["turn"]+1))
            assert all(x["status"] in ("pass", "fail") for x in t["tests"])
            assert all(x["status"] == "pass" for x in t["tests"]) == t["cumulatively_correct"]
            if t["cumulatively_correct"]:
                correct[(r["run_id"], t["turn"])] = t["extracted_code_sha256"]
    final = load("results/pilot/southeastcon-reuse-final.json")["records"]
    assert correct == {(r["run_id"], r["turn"]): r["extracted_code_sha256"] for r in final}
    counts = collections.Counter(r["reuse_class"] for r in final)
    assert counts == {"R1": 135, "R2": 20, "R3": 5}
    assert not any(r["condition"].endswith("retrieval") and r["reuse_class"] in ("R2", "R3") for r in final)
    a = load("results/pilot/southeastcon-reuse-agreement.json")
    pairs = a["comparisons"]
    assert len(pairs) == 30
    assert sum(r["author_reuse"] == r["reviewer_reuse"] for r in pairs) == 23
    assert sum(r["author_context"] == r["reviewer_context"] for r in pairs) == 29
    assert all((r["author_reuse"] in ("R2", "R3")) == (r["reviewer_reuse"] in ("R2", "R3")) for r in pairs)
    for dim, labels, k, w in (("reuse", ["R0","R1","R2","R3"], "author_reuse", "reviewer_reuse"),
                               ("context", ["C0","C1","C2","C3"], "author_context", "reviewer_context")):
        observed = sum(abs(labels.index(p[k])-labels.index(p[w])) for p in pairs)/len(pairs)
        expected = sum(abs(labels.index(p[k])-labels.index(q[w])) for p in pairs for q in pairs)/len(pairs)**2
        assert math.isclose(1-observed/expected, a[dim]["linear_weighted_kappa"])
    assert same_statistics(statistics.build(ROOT), load("results/pilot/southeastcon-paper-repetition-statistics.json")), "Repetition statistics mismatch"
    print("Verified manifest, 72 run records, 276 checkpoint/test histories, 160 correct labels, 30 review comparisons and repetition statistics.")


if __name__ == "__main__":
    main()
