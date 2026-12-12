#!/usr/bin/env python3
"""Derive repetition-level statistics from frozen functional and final reuse records."""
import argparse
import collections
import json
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(root, name):
    return json.loads((root / 'results/pilot' / name).read_text())


def build(root=ROOT):
    functional = load(root, 'southeastcon-replication-functional-summary.json')
    final = load(root, 'southeastcon-reuse-final.json')['records']
    preflight = load(root, 'southeastcon-replication-preflight.json')['run_identities']
    exclusions = load(root, 'pilot-b-functional-summary.json')['primary_eligibility']['excluded_checkpoints']
    excluded = {(e['slug'], e['turn']) for e in exclusions}
    assert len(excluded) == 4
    assert not any((r['task'], r['turn']) in excluded for r in final)
    removed_by_task = collections.Counter(e['slug'] for e in exclusions)
    removed_checks_by_task = collections.Counter()
    for e in exclusions:
        removed_checks_by_task[e['slug']] += e['checks_removed']
    key = lambda r: (r['run_id'], r['turn'], r['extracted_code_sha256'])
    assert len(final) == len(functional['eligible_checkpoints']) == 160
    assert {key(r) for r in final} == {key(r) for r in functional['eligible_checkpoints']}
    assert len(preflight) == len({r['run_id'] for r in preflight}) == 72
    correct = collections.Counter(r['run_id'] for r in final)
    missed = collections.Counter(r['run_id'] for r in final if r['reuse_class'] in ('R2', 'R3'))
    # Post-hoc matched-position sensitivity. Match by task/model/repetition/
    # turn, not by the generated method or an assumption of shared random seeds.
    def position(row):
        return (row['model'], row['task'], row['repetition'], row['turn'])

    guardrails = {position(r): r for r in final if r['condition'] == 'engineering-guardrails'}
    api = {position(r): r for r in final if r['condition'] == 'engineering-guardrails-retrieval'}
    assert len(guardrails) + len(api) == len(final)
    common = set(guardrails) & set(api)
    def is_missed(row):
        return row['reuse_class'] in ('R2', 'R3')

    matched = {
        'comparison': 'Descriptive, matched by model, task, repetition number and turn; only jointly correct checkpoints; no shared random seed assumed.',
        'jointly_correct_checkpoints': len(common),
        'jointly_correct_run_pairs': len({k[:3] for k in common}),
        'guardrails_only_correct': len(set(guardrails) - common),
        'api_only_correct': len(set(api) - common),
        'guardrails_missed_at_matched_positions': sum(is_missed(guardrails[k]) for k in common),
        'api_missed_at_matched_positions': sum(is_missed(api[k]) for k in common),
        'guardrails_missed_run_pairs': len({k[:3] for k in common if is_missed(guardrails[k])}),
        'api_missed_run_pairs': len({k[:3] for k in common if is_missed(api[k])}),
    }
    cells = []
    # Audit the original raw run records when locally available. This validates
    # both the frozen aggregate and the removal of invalid benchmark positions.
    record_root = root / 'data/generated-trajectories/southeastcon-replication'
    records = {p.parent.name: json.loads(p.read_text()) for p in record_root.glob('*/record.json')}
    raw = collections.Counter()
    if records:
        assert set(records) == {r['run_id'] for r in preflight}
        for run in records.values():
            for t in run['turns']:
                valid = (run['task_slug'], t['turn']) not in excluded
                raw['raw_checkpoints'] += 1
                raw['valid_checkpoints'] += valid
                raw['correct'] += bool(t['cumulatively_correct'])
                raw['excluded_correct'] += not valid and bool(t['cumulatively_correct'])
                for test in t['tests']:
                    raw['raw_test_executions'] += 1
                    raw['raw_test_passes'] += test['status'] == 'pass'
                    raw['valid_test_executions'] += valid
                    raw['valid_test_passes'] += valid and test['status'] == 'pass'
        assert raw == {'raw_checkpoints': 276, 'valid_checkpoints': 228, 'correct': 160,
                       'excluded_correct': 0, 'raw_test_executions': 696, 'raw_test_passes': 444,
                       'valid_test_executions': 528, 'valid_test_passes': 364}
    
    for cell in functional['task_cells']:
        group = {k: cell[k] for k in ('model', 'condition', 'task', 'repo')}
        runs = sorted((r for r in preflight if all(r[k] == group[k] for k in ('model', 'condition', 'task'))), key=lambda r: r['repetition'])
        assert [r['repetition'] for r in runs] == [1, 2, 3]
        counts = [correct[r['run_id']] for r in runs]
        misses = [missed[r['run_id']] for r in runs]
        assert sum(counts) == cell['cumulatively_correct_checkpoints']
        assert sum(c > 0 for c in counts) == cell['trajectories_with_correct_checkpoint']
        cells.append(dict(group, planned_checkpoints_per_run=cell['checkpoints']//3,
                          valid_checkpoints_per_run=cell['checkpoints']//3-removed_by_task[cell['task']],
                          correct_by_repetition=counts, missed_by_repetition=misses,
                          correct_mean=statistics.mean(counts), correct_sample_sd=statistics.stdev(counts),
                          missed_mean=statistics.mean(misses), missed_sample_sd=statistics.stdev(misses)))
    assert len(cells) == 24
    assert sum(sum(x['correct_by_repetition']) for x in cells) == 160
    assert sum(sum(x['missed_by_repetition']) for x in cells) == 25
    denominator = sum(3*x['valid_checkpoints_per_run'] for x in cells)
    assert denominator == 228
    assert sum(3*removed_checks_by_task[x['task']] for x in cells) == 168
    return {'unit': 'One fresh trajectory; three repetitions in each model/task/condition cell. Zero correct checkpoints is not evidence of reuse.',
            'excluded_reference_positions': exclusions, 'valid_checkpoints': denominator,
            'valid_test_executions': functional['overall']['expected_checks']-168,
            'raw_record_audit': dict(raw) if records else None, 'matched_position_sensitivity': matched, 'cells': cells}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, default=ROOT/'results/pilot/southeastcon-paper-repetition-statistics.json')
    args = p.parse_args()
    args.output.write_text(json.dumps(build(), indent=2)+'\n')


if __name__ == '__main__':
    main()
