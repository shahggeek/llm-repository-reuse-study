# Repository-Reuse Study — Public Evidence

This repository preserves the evidence for an empirical study of repository
reuse in LLM-generated Java code as software requirements evolve. It is an
evidence repository, not a manuscript repository. The research was conducted
in two stages; their observations must not be pooled as one experiment.

## Start here: two evidence collections

| Collection | Period | Scope and purpose | Immutable public snapshot |
|---|---|---|---|
| [December repeated experiment](replication/2026-12-11/README.md) | December 2026 | Main experimental evidence: 72 fresh trajectories, 276 checkpoints, two models, six tasks, two conditions, three repetitions | [`6d2e327`](https://github.com/shahggeek/llm-repository-reuse-study/tree/6d2e327c70a13f0f44587963e529786ef0851de9/replication/2026-12-11) |
| [Original exploratory study](EVIDENCE_PACKAGE_README.md) | September–October 2026 | Pilot A, amendment, Pilots B/C, task selection, rubric development, and practitioner feedback; 44 archived runs and 147 model turns | [`6960476`](https://github.com/shahggeek/llm-repository-reuse-study/tree/69604769fe2142876fa08e3aa737e704f91f1c4a) |

The December experiment uses a new balanced set of runs, rather than counting
September runs as repetitions. The four practitioner assessments concern
selected exploratory-study implementations; the second reuse reviewer assessed
30 implementations from the December experiment. The main unit of analysis is
a trajectory (run). Successive checkpoints within a run are dependent.

### December evidence map

- [Replication protocol](replication/2026-12-11/docs/southeastcon-replication-protocol.md)
  — configuration, task selection, model amendment and analysis boundaries.
- [Reuse-review protocol](replication/2026-12-11/docs/southeastcon-reuse-review-protocol.md)
  — rating selection, conditions, reviewer blinding and agreement procedure.
- [Study-specific reuse rubric](replication/2026-12-11/analysis/rq2/reuse-rubric.md)
  and [candidate guide](replication/2026-12-11/experiment/southeastcon-reuse-candidate-guide.json).
- [Run records](replication/2026-12-11/data/generated-trajectories/southeastcon-replication)
  — generated methods, prompt hashes and cumulative test histories.
- [Functional summary](replication/2026-12-11/results/pilot/southeastcon-replication-functional-summary.json),
  [final labels](replication/2026-12-11/results/pilot/southeastcon-reuse-final.json),
  [reuse summary](replication/2026-12-11/results/pilot/southeastcon-reuse-final-summary.json),
  [agreement](replication/2026-12-11/results/pilot/southeastcon-reuse-agreement.json) and
  [repetition statistics](replication/2026-12-11/results/pilot/southeastcon-paper-repetition-statistics.json).
- [Seeded reviewer sample verifier](replication/2026-12-11/scripts/verify_reviewer_sample.py)
  and [score-provider diagnostic summary](replication/2026-12-11/results/pilot/southeastcon-score-provider-diagnostics.json)
  provide additional public-safe checks; the latter is derived from archived
  compiler diagnostics, not from a new execution.
- [December manifest](replication/2026-12-11/MANIFEST.json) — file inventory and hashes.

### Historical evidence map

- [Exploratory methodology](docs/methodology.md), [frozen pilot protocol](docs/pilot-protocol.md)
  and [decision log](docs/decisions.md) document the evolution of the original study.
- [Experimental definitions](experiment/), [generated trajectories](data/generated-trajectories/),
  [processed tables](data/processed/), [results](results/pilot/) and [analysis](analysis/)
  preserve the earlier evidence, including negative results and documented corrections.
- [Exploratory reproduction guide](artifacts/SUBMISSION_ARTIFACT_README.md) gives
  the legacy summary and prompt-reconstruction procedures.
- [Human-review ethics record](docs/practitioner-ethics-record.md) documents the
  historical reviewer procedures and consent; the December package documents its own review.

## Verify the public evidence

From a clean clone of the current main branch, use Python 3.12 or 3.13 (the
versions configured in the automated workflow):

```bash
make evidence-check
```

This runs the historical unit tests and protocol/inventory checks, verifies
all published root-manifest entries against their actual bytes, and executes
the December package verifier. The latter recomputes the functional totals,
reuse and reviewer agreement, and repetition statistics from the curated records.
It also reconstructs the selected review pairs and checks the diagnostic
summary against the released code and first-turn test outcomes.

For individual checks:

```bash
make check                       # historical core tests and protocol checks
make verify-published            # both public manifests and December statistics
```

A few historical tests require intentionally excluded reviewer workbooks,
archived local task packets, optional parsing libraries or the separately
obtained benchmark; they are reported as skipped rather than implied to pass.
Offline verification is not a fresh run of Java tests or an LLM experiment.
For the December package's optional Docker retest and prompt reconstruction,
see its [README](replication/2026-12-11/README.md). For historical prompt
reconstruction, see the [exploratory guide](artifacts/SUBMISSION_ARTIFACT_README.md).

## Public history provenance

The September–October public Git history was derived from the private working
history by filtering paths. Original dates, messages and the public-safe
changes were retained; commit hashes necessarily differ. Earlier messages may
refer to excluded manuscript or handoff material. Those files are not present
in the published history.

The December extension was released as a single curated evidence commit after
separate protocol, experiment, evaluation and review work in the private
research history. The release commit is not a claim that the research was
conducted in one commit or a public preregistration. The frozen configuration,
preflight identities, run timestamps and prompt hashes are preserved in the
extension. See [public release history](docs/public-release-history.md) for
scope, chronology, and documented corrections.

The current root `MANIFEST.json` inventories the historical evidence plus
current navigation and verification tooling. The December subtree has its own
manifest. The cited older snapshots are unchanged; this maintenance update
does not alter either collection's experimental observations or classifications.
The December verifier tolerates only tiny cross-version floating-point
roundoff when recomputing statistics.

## Privacy and licensing

Manuscript sources and PDFs, private correspondence, reviewer workbooks,
identity mappings, internal handoff files and machine-specific failure logs are
excluded. Private provider identifiers are pseudonymized or omitted. The
benchmark-authored instructions and rendered prompts are omitted from the
public evidence and can be checked locally against recorded SHA-256 hashes
using a separately obtained SR-Eval checkout at
`6cf948d69427687bf61042640223d5b318f7bc4c`.

The Apache-2.0 license applies only to study-authored materials defined in
[LICENSE_SCOPE.md](LICENSE_SCOPE.md). See [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md)
for attribution and limitations on benchmark, generated-code and practitioner
evidence. These results are task-bounded descriptive observations, not an
estimate of missed reuse across all LLMs or a general causal retrieval effect.
