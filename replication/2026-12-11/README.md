# Repository reuse study: December replication evidence

This extension is separate from the original public exploratory study
(snapshot 69604769fe2142876fa08e3aa737e704f91f1c4a).
It covers the balanced 72-run Java SR-Eval replication and does not replace
the original study or contain the manuscript. This versioned evidence extension preserves the original exploratory snapshot
and contains the independently generated December replication data.

## Verification

From this folder, run:

    python3 scripts/verify_southeastcon_evidence.py

This checks the manifest and recomputes the functional totals, reference
filter, reuse totals, pre-adjudication reviewer agreement, and repetition
statistics. It additionally reconstructs the exact 15-pair reviewer sample
and validates the sanitized score-provider diagnostic summary. The generated
methods and per-test pass/fail histories are
preserved. Numeric comparisons of derived floating-point statistics tolerate
only rounding differences (relative and absolute tolerance 1e-12); counts,
labels and file hashes remain exact. Raw provider event streams, private reviewer responses and
identifiers, and verbose test logs are intentionally not included.

The additional [diagnostic summary](results/pilot/southeastcon-score-provider-diagnostics.json)
was derived on 2026-12-13 from archived compiler diagnostics. It records the
12 first-turn `randomAccessScoreProvider` failures by run and ties them to
public code hashes and test outcomes. It does not expose the original logs or
claim that the compiler was rerun. The [sample verifier](scripts/verify_reviewer_sample.py)
reproduces the deterministic selection and A/B ordering without using reuse
labels. Both additions are public-safe audit aids, not new experimental runs.

The benchmark instructions and rendered prompts are omitted because the
benchmark source does not provide a redistribution license. With a separately
obtained checkout of SR-Eval at
6cf948d69427687bf61042640223d5b318f7bc4c, run:

    python3 scripts/reconstruct_southeastcon_prompts.py --sr-eval /path/to/SR-Eval

All 276 instruction and rendered-prompt hashes should match. The source
record hashes are provided in MANIFEST.json; transformed records are not
byte-identical to the private originals.

## Analysis boundary

The 72 runs include 276 checkpoints and 696 test executions. The earlier
benchmark reference audit identified four invalid positions per set of six
tasks. All 48 corresponding replication checkpoints failed. Excluding them
leaves 228 reference-valid positions and 160 correct checkpoints; the
reuse label population does not change. Checkpoints within a run are
dependent. The two models share a provider family, the tasks are purposive,
and the API packets are curated rather than automatically retrieved.

The post-hoc matched-position check finds 74 jointly passing checkpoint
positions (28 run pairs), 25 missed-reuse outputs with guardrails and none
with API context. Twelve additional positions pass only with API context.
Matching is by model, task, repetition number and turn, not by shared RNG seed.

The rating guide is study-specific. Primary labels were author-approved
after AI-assisted preliminary classification; the second review used
no AI according to the author's confirmation. The primary analyst was not
blinded to the returned review. The agreement records retain the original
categorical labels before adjudication. Documented consent covers the December
review and anonymized release; private consent documentation is not included.

See LICENSE_SCOPE.md and THIRD_PARTY_LICENSES.md for attribution and rights.
Generated methods are experimental observations and are not relicensed as
study-authored software. The new package is not a substitute for the
original public exploratory evidence.


## Optional functional retest (separate from offline verification)

Obtain the pinned SR-Eval checkout and load its original Java Docker image
from the benchmark-repository setup instructions. Start a dedicated disposable,
long-running Java container; do not use that container concurrently for other
tasks. Install the benchmark-compatible Docker Python SDK (the original study
used docker==7.1.0). The standalone wrapper imports the benchmark's JavaRepoClient,
uses the supplied generated methods and the benchmark's test definitions,
and reruns all tests from turn 1 through the current turn. For example:

    python3 scripts/retest_southeastcon_evidence.py --sr-eval /path/to/SR-Eval --container dedicated-java-container --output /tmp/retest.json

Use --run-id to restrict a first verification to one run. This writes a
new external comparison report rather than changing the original evidence.
Full Docker retesting is optional and requires the separately obtained
benchmark environment; the offline verifier does not itself rerun Java tests.
