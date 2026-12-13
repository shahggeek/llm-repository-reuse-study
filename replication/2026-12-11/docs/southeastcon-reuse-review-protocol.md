# SoutheastCon Reuse-Review Protocol

Status: frozen on 2026-12-11 before any reuse label was assigned for the
replication batch.

## Eligible population

The cumulative functional evaluation produced 160 correct checkpoints across
58 of the 72 trajectories. Only these checkpoints are eligible for the reuse
analysis. `randomAccessScoreProvider` produced no correct checkpoint in any
model-condition cell, so it remains in the functional results as an integration
failure but contributes no reuse observation.

The author will assign R0--R3 and C0--C3 labels to all 160 eligible checkpoints.
The frozen population and blank fields were recorded in
`results/pilot/southeastcon-reuse-primary-template.csv` in the private
research archive. The blank template is not redistributed. Reviewers can
inspect the public eligible population in [the functional summary](../results/pilot/southeastcon-replication-functional-summary.json)
and the [final reuse ratings](../results/pilot/southeastcon-reuse-final.json).

## Second-reviewer sample

The second reviewer receives 15 matched A/B pairs, or 30 implementations. Each
pair uses the same model, task, repetition, and turn; one implementation comes
from engineering guardrails and the other from guardrails plus the repository
API packet. Both members of every pair passed the same cumulative functional
checkpoint.

The sample contains three pairs for each of the five eligible tasks. It includes
one pair from every model-task stratum, plus one seeded additional pair per task.
The additional-pair allocation produces eight GPT-5.6 cases and seven GPT-6.1
cases. Conditions are exactly balanced at 15 implementations each. Selection
uses functional eligibility and seed `20261211`; it does not use reuse labels.

The A/B order is also determined from the recorded seed. The original
concealed mapping (`results/pilot/southeastcon-reuse-review-blind-key.json`)
and reviewer-facing materials remain in the private research archive. The
released [agreement comparisons](../results/pilot/southeastcon-reuse-agreement.json)
contain the recorded case-to-implementation assignments and pre-adjudication
ratings. Run `python3 scripts/verify_reviewer_sample.py` from the replication
folder to reconstruct the original sample and A/B assignments using functional
eligibility alone. The original reviewer package omitted model, condition,
repetition, run identity, and author labels.

## Blinding boundary

The reviewer is blinded to analyst labels and condition names, not to treatment
content. The exact prompt must remain visible for C0--C3 classification, and an
explicit repository packet can therefore reveal which implementation received
more API context. The study will describe this limit directly rather than call
the review fully treatment-blinded.

## Review procedure

For every implementation, the reviewer records:

- one R0--R3 reuse class;
- one C0--C3 context class for the principal candidate that determines the R
  judgment;
- the candidate method or field;
- concrete implementation and prompt evidence;
- the maintenance consequence; and
- confidence.

Secondary candidates whose visibility differs are recorded in the evidence
field. A helper is not counted against an implementation when the behavior it
serves is never constructed. The reviewer evaluates reuse rather than general
style or functional correctness and completes the review without AI
assistance.

## Agreement and adjudication

Agreement will be calculated before adjudication for the 30 sampled
implementations. Report exact agreement and linear-weighted Cohen's kappa for
R0--R3 and C0--C3, plus exact agreement for the binary missed-reuse grouping
R2/R3 versus R0/R1. Any disagreement will retain both original labels and a
documented final adjudication. Turns remain dependent observations; agreement
statistics describe the sampled classifications and do not change the
trajectory-level unit used for experimental inference.
