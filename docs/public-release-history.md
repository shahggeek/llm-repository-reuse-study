# Public release history and interpretation

This dated note (2026-12-13) explains the two public evidence collections and
how to read the historical commits. It is not a replacement for the frozen
research records, protocols, or previous public snapshots.

## Evidence timeline

| Period | Research stage | Public evidence |
|---|---|---|
| 2026-09-04 | Benchmark and Pilot A protocol, initial generation and cumulative tests | Early commits beginning `2886b98` |
| 2026-09-22–23 | Amendment, prompt-context audit, structural and reuse calibration, review | Historical Pilot A records and decisions |
| 2026-09-24–27 | Targeted Pilot B, review consistency correction and Pilot C boundary check | Historical Pilot B/C records and decisions |
| 2026-10-03–17 | Practitioner results, consent documentation and privacy-filtered evidence release | Original public snapshot `69604769fe2142876fa08e3aa737e704f91f1c4a` |
| 2026-12-11 (UTC) | Balanced two-model repeated experiment and reuse assessment; protocol work began on December 10 in US Eastern time | December evidence extension released at `6d2e327c70a13f0f44587963e529786ef0851de9` |
| 2026-12-13 | Documentation, navigation and verification audit | Subsequent public maintenance; no changes to experimental observations |

The public history before the December extension is a path-filtered derivative
of the private history. The December release consolidates only public-safe
files after separately recorded protocol preparation, model availability
amendment, generation, functional evaluation, reviewer sampling and final
classification work. It is not an independently timestamped public
preregistration. The package preserves the frozen execution design and
pre-contact metadata; the underlying private history is retained by the author.

## Historical corrections and scope

- `434edb1` and `c9c9ea8` contain messages or historical navigation referring
  to a handoff or manuscript. Their private files were excluded from the
  public history. The current repository contains only evidence and tooling.
- `90911f1` records a transparent Pilot A reuse-subclass correction (R2 to R3)
  after applying the same rubric boundary in Pilot B. The binary missed-reuse
  outcome and context rating did not change. The prior value is preserved in
  the history and the explicit correction record.
- `bae65ec` changed ignore rules before the root manifest was refreshed. The
  subsequent release repaired that mismatch; the experimental data were not
  modified by the ignore-rule change.
- `162dc75` added reviewer education information reported by the author.
  `b69a970` removed that information because the frozen review intake did
  not collect it. The underlying ratings and measured outcomes were unchanged.
  The paper-facing evidence uses the documented Java experience and judgments
  rather than uncollected qualifications.
- The older documents use the original conference artifact terminology and
  the original research-question numbering. These identify the historical
  study, not a second current release or a second published paper. The word
  "preregistered" in the earlier decision log refers to a version-controlled,
  predeclared protocol; no external preregistration is asserted.
- The historical 44 run records/147 model turns and the new 72 run
  records/276 checkpoints are distinct collections. The former includes
  original and amendment runs, not just the adjusted Pilot A sample.

## Verification boundaries

The original public snapshot and the December release are retained at their
immutable commit IDs. The current root manifest records the current root
inventory, including documentation and verification updates. Its legacy
source-commit field identifies the source used in the original evidence
release; it is not a public commit locator. The December manifest separately
binds the December subtree, including the later verifier-only compatibility
update. The original December release remains unchanged at its cited commit. A public Git commit provides a versioned
locator; no DOI or permanent archive deposit is claimed.

The October archive-builder remains for historical reproduction. Use the
original snapshot to reconstruct that archive; use the current top-level
verification command for the combined repository. Historical archive checks
and December offline checks do not repeat generation or Docker tests.

A clean-clone check also found that Python versions can differ in the last
floating-point digit of derived standard deviations. The current verifier
compares floating-point statistics within 1e-12 but preserves exact counts,
labels, keys, and file hashes. The released statistics themselves were not
changed.

A further public-only audit added a sanitized summary of the 12 archived
first-turn score-provider compiler errors and a deterministic sample verifier.
The summary is derived from the private archived logs, not a new experiment;
only public run IDs, code hashes, categorical diagnostics and API names are
released. The sample verifier uses the already recorded seed and eligible
functional records. The original cited December snapshot and all original
observations remain unchanged.
