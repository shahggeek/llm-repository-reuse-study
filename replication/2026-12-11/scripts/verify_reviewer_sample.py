#!/usr/bin/env python3
"""Reconstruct the frozen review sample from public functional eligibility only."""
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEED = 20261211
G = "engineering-guardrails"
API = "engineering-guardrails-retrieval"
TASK_ORDER = ["loadDocuments", "addInOrder", "ensureCapacity", "nodeArrayMerge", "diff"]
EXCLUDED_TASK = "randomAccessScoreProvider"


def stable_score(*parts):
    return hashlib.sha256("|".join([str(SEED), *(str(x) for x in parts)]).encode()).hexdigest()


def choose_pairs(eligible, models):
    """Original seeded selection rule, without any access to reuse labels."""
    assert len(models) == 2 and len(set(models)) == 2
    index = {(r["model"], r["condition"], r["task"], int(r["repetition"]), int(r["turn"])): r
             for r in eligible}
    assert len(index) == len(eligible)
    assert all(r["task"] in TASK_ORDER for r in eligible), "Unexpected eligible task"

    def matched(model, task):
        g = {(rep, turn) for m, c, t, rep, turn in index if (m, c, t) == (model, G, task)}
        api = {(rep, turn) for m, c, t, rep, turn in index if (m, c, t) == (model, API, task)}
        return sorted(g & api)

    selected = defaultdict(list)
    cases = []
    for task in TASK_ORDER:
        for model in models:
            rep, turn = min(matched(model, task), key=lambda x: stable_score("base", model, task, *x))
            selected[(model, task)].append((rep, turn))
            cases.append((model, task, rep, turn))
    shuffled = sorted(TASK_ORDER, key=lambda t: stable_score("extra-model", t))
    extra_model = {task: models[0] if i < 3 else models[1] for i, task in enumerate(shuffled)}
    for task in TASK_ORDER:
        model = extra_model[task]
        candidates = [x for x in matched(model, task) if x not in selected[(model, task)]]
        rep, turn = min(candidates, key=lambda x: stable_score("extra", model, task, *x))
        cases.append((model, task, rep, turn))
    cases.sort(key=lambda x: (TASK_ORDER.index(x[1]), models.index(x[0]), x[2], x[3]))
    assert Counter(x[1] for x in cases) == Counter({t: 3 for t in TASK_ORDER})
    assert Counter(x[0] for x in cases) == {models[0]: 8, models[1]: 7}
    return cases, index


def verify_sample(eligible, models, comparisons):
    cases, index = choose_pairs(eligible, models)
    expected = {}
    for offset, (model, task, rep, turn) in enumerate(cases, start=101):
        case_id = f"SEC-RV-{offset}"
        order = (API, G) if int(stable_score("variant-order", case_id), 16) % 2 else (G, API)
        for variant, condition in zip(("A", "B"), order):
            expected[(case_id, variant)] = (index[(model, condition, task, rep, turn)]["run_id"], turn)
    actual = {(r["case_id"], r["variant"]): (r["run_id"], int(r["turn"])) for r in comparisons}
    assert len(comparisons) == len(actual) == 30, "Duplicate or missing comparison"
    assert actual == expected, "Recorded review sample does not match the frozen selection rule"
    return len(cases)


def verify(root=ROOT):
    def load(path):
        return json.loads((root / path).read_text())
    eligible = load("results/pilot/southeastcon-replication-functional-summary.json")["eligible_checkpoints"]
    models = [x["slug"] for x in load("experiment/config/southeastcon-replication.json")["models"]]
    comparisons = load("results/pilot/southeastcon-reuse-agreement.json")["comparisons"]
    n = verify_sample(eligible, models, comparisons)
    print(f"Verified seeded selection of {n} matched pairs and all {2*n} recorded A/B assignments.")


if __name__ == "__main__":
    verify()
