# Decision Log

This is an append-only research log. Amend a decision with a new dated entry;
do not silently rewrite earlier rationale after results are known.

## 2026-09-04 — Public-data boundary

Use public SR-Eval artifacts and study-generated data only. Employer code,
internal prompts, company framework implementations, and proprietary examples
are out of scope.

## 2026-09-04 — Benchmark and revision

Use SR-Eval's Java repository-level dataset at commit
`6cf948d69427687bf61042640223d5b318f7bc4c`. Do not vendor the benchmark. A local
ignored checkout is prepared from the pinned revision.

## 2026-09-04 — Pilot sample

Freeze 18 trajectories: 12 structurally rich primary cases and 6 controls. The
selection is keyed by SR-Eval `hash_id`, so overloaded method names cannot select
the wrong task. Replacement is allowed only for pre-generation executability
failures and must be logged before inspecting model output.

## 2026-09-04 — Model configuration

Use GPT-5.6 Sol with High reasoning and automatic model routing disabled. Use
one independent run per task/condition in the methodology pilot. Record the
exact displayed model and product/interface metadata for every run.

## 2026-09-04 — Prompting strategy

Use SR-Eval's base/generated-history code-edit strategy. Turn 1 receives
repository context plus the first instruction. Each later turn receives the
immediately preceding generated method plus the new instruction. No test
feedback or repair attempt is included in the first-pass trajectory.

## 2026-09-04 — Functional gate

Evaluate checkpoint `t` with all tests from turns `1..t`. Retain every output;
use cumulatively correct checkpoints for primary structural and reuse analyses.

## 2026-09-04 — Two-stage pilot

Pilot A measures natural structural overhead and missed reuse across all 18
tasks without added engineering guardrails. Pilot B repeats six preselected,
reuse-sensitive tasks with one identical frozen guardrail block. Human review is
discussed as an implication, not evaluated as a treatment.

## 2026-09-04 — Metrics

Report structural dimensions individually rather than constructing a composite
quality score. Compare each generated checkpoint to its same-turn SR-Eval
reference implementation and calculate absolute and normalized overhead.

## 2026-09-23 — Reuse rubric calibration

Retain the frozen R0–R3 reuse rubric and add an orthogonal C0–C3 context
availability code. A repository-level R2/R3 event is not attributed to the
model when the relevant abstraction was absent from the supplied context.

The high-recall call-difference screen flags 14/24 correct checkpoints for
manual review. A one-checkpoint-per-trajectory calibration sample contains one
R0, five R1, two R2, and two R3 classifications. All four provisional R2/R3
events are C1 (repository-only/latent), not explicit or discoverable in the
prompt. Therefore, treat reuse as a credible but not yet publication-ready
signal and frame the immediate hypothesis around context coverage.

Pilot A deliberately used an empty read-only working directory. Do not claim
that the model could inspect the full repository. Before Pilot B, decide
explicitly whether the frozen guardrail pair measures prompting under the same
limited context or whether a separately named retrieval-supported condition is
needed. Do not silently alter the frozen protocol.

Prepared a blinded independent-review packet containing randomized A/B
implementations for one checkpoint from each represented trajectory. The
reviewer must classify both variants without access to the concealed mapping or
primary labels. Agreement will be calculated only after submission using exact
agreement, binary missed-reuse agreement, and linearly weighted Cohen's kappa.

After the reviewer asked how to choose a candidate symbol for the first case,
clarified the protocol before any completed review was submitted. Added a
neutral `Case Guide` sheet listing the same candidate symbols and comparison
questions for both A and B in every case. The guide does not identify code
origin or prescribe R/C labels. This changes candidate discovery from an
unstructured reviewer task into a standardized rubric input and should be used
by both reviewers in any later replication.

## 2026-09-23 — Independent reuse review and adjudication

Preserved the completed five-sheet workbook and extracted all 20 A/B responses
before inspecting the concealed mapping. On the ten generated checkpoints, the
primary and independent reviewers achieved 9/10 exact R0–R3 agreement (90%;
linearly weighted Cohen's κ = 0.889), 10/10 agreement on the binary R2/R3
missed-reuse decision, and 8/10 exact C0–C3 agreement (80%; linearly weighted
κ = 0.841). Treat these statistics as descriptive because the sample is small
and purposive.

Adjudicate `loadDocuments` as R1 rather than R0 because `Files.isDirectory()`
materially performs the requested operation without duplicating repository
policy. Adjudicate `addInOrder` and `invert` as C2 rather than C1 because the
supplied imports/types provide plausible indirect cues toward the relevant
abstraction families, although the applicable helpers are not named or shown.
Keep both reviewers' original labels and the pre-adjudication agreement output
unchanged.

The four R2/R3 events remain unchanged. Two are C1 (`nodeArrayMerge`,
`encodeAnisotropic`) and two are C2 (`addInOrder`, `invert`); none is C3. The
supported claim is therefore narrower than "the model ignored explicit reuse
opportunities" but stronger than an entirely latent-context explanation: the
model sometimes missed repository reuse when only indirect cues were supplied.
The clarified rubric is stable enough to apply to all 24 eligible correct
checkpoints before freezing the paper direction.

## 2026-09-23 — Complete Pilot A reuse review and NARROW decision

Applied the clarified R0–R3/C0–C3 rubric to all 24 eligible correct
checkpoints. After the 2026-09-26 cross-pilot consistency correction, the
paper-facing counts are R0=0, R1=13, R2=7, and R3=4. The 11 R2/R3
checkpoint observations are concentrated in four of ten trajectories:
`addInOrder` (1/2), `encodeAnisotropic` (2/2), `invert` (4/4), and
`nodeArrayMerge` (4/4). Treat repeated checkpoints as dependent observations
and report both 11/24 checkpoints and 4/10 trajectories.

Of the 11 R2/R3 observations, six are C1 and five are C2; none is C3. Freeze
the Pilot A paper direction as **NARROW**: repository-level missed reuse and
its persistence under progressive evolution when relevant abstractions are
latent or only indirectly cued. Do not claim that the model ignores explicitly
supplied helpers, and do not present 11/24 as a population estimate.

The high-recall call-difference screen captured all 11 reviewed R2/R3
checkpoints and produced three false positives in this pool. Use it as triage,
not as an automatic defect label or an external performance estimate.

The exact turn-2 prompt for `ensureCapacity` includes `ArrayUtil.grow()` in the
previous generated method. Correct its full-review context label from C2 to C3.
This is a prompt-provenance correction to the calibration packet, which exposed
only the initial context slice. Preserve the raw reviewer labels and agreement
statistics; the checkpoint remains R1 and no missed-reuse conclusion changes.

Pilot B should now test the context mechanism directly. Preserve the original
frozen guardrail comparison, and make the next explicit design decision about
a separately named retrieval-supported condition that exposes candidate
helpers or a read-only repository checkout.

## 2026-09-24 — Pilot B three-condition mechanism probe frozen

Freeze Pilot B as a three-condition exploratory mechanism probe on six tasks:
`loadDocuments`, `addInOrder`, `ensureCapacity`, `nodeArrayMerge`,
`randomAccessScoreProvider`, and `diff`. Reuse the existing adjusted Pilot A
trajectory as the baseline; do not regenerate it. Generate one fresh
guardrails-only trajectory and one fresh guardrails-plus-retrieval trajectory
per task, for 12 new trajectories total.

Use short task-specific retrieval packets containing no more than four API
declarations and repository-derived behavioral contracts. Do not include
reference solutions, tests, Pilot A generated code, or test outcomes. Append
the same frozen engineering guardrails to both new conditions, and append the
retrieval header and task packet only in the retrieval condition. Supply the
literal repository-compatible target signature on every turn-1 prompt.

The retrieval candidates were identified after the Pilot A reuse audit. Treat
the retrieval contrast as a targeted, outcome-informed mechanism probe and not
as a general retrieval-system evaluation or a population-level causal effect.
With one run per task and condition, report paired task outcomes and trajectory
dependence explicitly.

## 2026-09-24 — Pilot B provenance audit and execution preflight

Before any Pilot B model contact, re-audit the frozen configuration, evidence
cards, benchmark identities, baseline records, and prompt rendering. Add a
canonical SHA-256 over each task's exact supplied context and ordered turn
instructions; this closes a provenance gap left by pinning only the benchmark
commit and task hash. Record the change as Pilot B configuration revision 2;
the tasks, conditions, model, prompts, and retrieval treatment are unchanged.

Add isolated Pilot B generation and cumulative-evaluation runners. The runner
refuses to generate the baseline, refuses to overwrite an existing run,
requires Codex CLI 0.153.0, checks all frozen hashes, and records retrieval
provenance in run-record schema version 2. Preflight renders 46 prompt
skeletons for 12 new trajectories and verifies that each retrieval prompt is
identical to its guardrails-only counterpart up to the appended retrieval
material. The preflight completed successfully for all six tasks, 12 planned
new trajectories, and 46 turn-level prompt skeletons without contacting the
model. Preserve its summary in `results/pilot/pilot-b-preflight-summary.json`.

## 2026-09-04 — Pre-generation replacement of `between`

Exclude SR-Eval task `895990b3a5c56f093bdb72e6` (`between`) after its pinned
reference trajectory failed 5 of 10 cumulative checks in the smoke test. This
is a genuine cross-turn inconsistency: turn 1 requires a placeholder return of
`0.0`, later turns require computed cosine similarity, and turn 4 restores
exception messages that contradict turns 2 and 3. The same-turn checks all
passed, ruling out the container, build, and line-range mechanisms.

Replace it before any model generation with four-turn Java task
`6f8e8f1f18bd0ff1f3419f91` (`copyToTarget`). It preserves the primary stratum,
turn count, and progressive structural profile. Keep the failed smoke report as
an ignored local artifact and record its aggregate result here so the exclusion
remains auditable.

## 2026-09-04 — Reference-screen eligibility

Apply the cumulative functional gate at checkpoint level. A trajectory remains
in the pilot when every same-turn reference check is executable, but any
checkpoint that fails one or more tests from turns `1..t` is ineligible for the
primary structural and reuse analyses. Report those failures as benchmark
cross-turn incompatibilities and retain them for the regression analysis. This
clarifies the earlier task-level smoke criterion and avoids replacing useful
trajectories with leftover tasks whose supplied tests do not exercise the target
method.

## 2026-09-04 — Pre-generation replacement of `stream`

Exclude SR-Eval task `cf95a66e04f941a76d4b3552` (`stream`) after all six
reference checks failed, including every same-turn check. The pinned Spring AI
module fails compilation because `OpenAiChatModel` calls a protected
`AssistantMessage` constructor, independently of the injected method and test.

Replace it before model generation with three-turn control task
`3311fcb30839fc3620dccd19` (`methodToProperty`). The replacement keeps the
control stratum and turn count and supplies directly targeted, progressively
extended tests. Its pre-generation screen passes all three same-turn checks and
four of six cumulative checks; the two incompatible earlier-turn checks are
retained as ineligible checkpoints under the eligibility rule above.

## 2026-09-04 — Final pre-generation reference screen

The final 18-task sample passes 167 of 176 cumulative reference checks. All 70
same-turn checks pass, so every selected trajectory is executable. Sixty-two of
70 checkpoints pass every test from turns `1..t` and are eligible for the
primary structural and reuse analyses.

The eight ineligible checkpoints are confined to five trajectories:
`nodeArrayMerge` checkpoint 5, `randomAccessScoreProvider` checkpoint 4,
`methodToProperty` checkpoints 2–3, `underlineToCamel` checkpoints 2–3, and
`loadDocuments` checkpoints 2–3. Their nine failed test executions are retained
for regression analysis. No model output was generated or inspected before
these decisions were frozen.

## 2026-09-04 — Pilot A execution interface

Freeze Pilot A batch `pilot-a-20260904T213806Z`. Execute each trajectory in a
fresh resumable Codex CLI 0.153.0 session with explicit model slug
`gpt-5.6-sol`, High reasoning, and automatic routing disabled. Deliver the
frozen system prompt using `model_instructions_file`, disable web search, and
use a read-only empty session directory so the model cannot inspect benchmark
solutions or tests. Record raw CLI events and the unmodified final response for
every turn. Do not retry a model response or provide test feedback.

## 2026-09-04 — Pilot A generation closed

Pilot A batch `pilot-a-20260904T213806Z` completed all 18 independent
trajectories and all 70 planned turns. Each run has a unique Codex session ID;
every turn has a raw response, one extracted Java code block, and a usage
record. No model response was retried. These batch invariants were checked
before generated code was functionally tested or its contents were inspected.

## 2026-09-04 — Pilot A cumulative functional evaluation complete

Execute all 176 planned tests across the 70 generated checkpoints in batch
`pilot-a-20260904T213806Z`. Sixty checks pass and 116 fail. Twenty-two
checkpoints are cumulatively correct, spanning nine of the 18 trajectories.
Twenty-seven of 70 same-turn checks pass. All run records now contain complete
per-test outcomes and no checkpoint has an unknown cumulative status.

These counts are the unfiltered generated-code results. Apply the separately
frozen reference-eligibility screen before selecting checkpoints for structural
or reuse analysis. No structural analysis or Pilot B generation had begun when
this functional result was recorded.

## 2026-09-04 — Pilot A amendment replacements selected

Preserve the original Pilot A manifest and batch unchanged. Select two unused
SR-Eval tasks for a separate amendment after identifying supplied-signature
defects that confound every checkpoint of `copyToTarget` and `mergeBeans`.

Replace four-turn primary task `copyToTarget` with JVector task `rerank`
(`697f7351aaff39abd8dd4696`). Its evolving threshold, fallback, ranking, and
approximate-score requirements preserve the primary structural stratum. All 10
cumulative reference checks pass.

Replace three-turn reuse-sensitive control `mergeBeans` with JVector task
`addInOrder` (`892c3ff660b30a2824182053`). It has a stable signature and an
explicit opportunity to reuse `growArrays()` before adding an ordering
invariant, so it remains suitable for the Pilot B pair. All six cumulative
reference checks pass.

Reject Spring AI task `mergeOptions` (`9c74edf900020dff2741ee21`) after all six
reference checks fail compilation because the pinned module's tests import a
missing `EmbeddingOptionsBuilder`. No model output was generated for any
replacement during selection. The amendment remains selected but not generated.

## 2026-09-23 — Pilot A amendment execution frozen

Freeze amendment batch `pilot-a-amendment-20260923T012647Z` with two baseline
trajectories: four-turn `rerank` and three-turn `addInOrder`. Reuse the frozen
Pilot A model, reasoning effort, prompts, system instructions, read-only
sandbox, no-feedback rule, and one-run-per-task policy. Pin the amendment to the
SHA-256 digest of `experiment/config/protocol.json` so later protocol edits
cannot silently change this batch.

Keep amendment task packets, isolated Codex sessions, raw generations, and the
functional report in amendment-specific directories. Refuse to overwrite an
existing run. Use Codex CLI 0.153.0, matching the original Pilot A execution
interface; stage that exact version locally because the desktop-bundled CLI has
advanced to 0.153.1. No amendment model output had been generated when this
execution configuration was frozen.

## 2026-09-23 — Pilot A amendment closed and functional gate passed

Close amendment batch `pilot-a-amendment-20260923T012647Z` after generating all
seven planned turns in two unique, fresh Codex sessions. No model response was
retried and no test feedback was provided. Preserve one failed startup trace
under `work/infrastructure-failures`; it occurred before model contact because
the Codex state database was initially read-only and therefore qualifies as an
infrastructure retry under the frozen protocol.

The amendment passes 5 of 16 cumulative checks and produces 2 of 7
cumulatively correct checkpoints. `rerank` fails all ten checks because its
generated implementations do not compile against the pinned repository APIs.
`addInOrder` passes checkpoints 1 and 2; checkpoint 3 preserves the earlier
tests but fails its new ordering-validation test at runtime.

Substituting these two runs for `copyToTarget` and `mergeBeans` yields 65 of 176
passed checks, 24 of 70 cumulatively correct checkpoints, 29 of 70 passed
same-turn checks, and 10 of 18 trajectories with at least one correct
checkpoint. After the eight frozen reference-ineligible checkpoints and
prompt-confounded `set` checkpoint 1 are removed, the primary pool contains 61
eligible checkpoints and 151 checks. Twenty-four checkpoints across ten
trajectories are cumulatively correct and eligible for structural/reuse
analysis.

The functional gate outcome is **PROCEED**: begin structural measurement and
reuse-feasibility analysis on those 24 checkpoints. Do not yet assign the final
GO/NARROW/PIVOT outcome; the frozen decision rule also requires evidence that
structural metrics vary meaningfully and missed-reuse judgments are
operationalizable.

## 2026-09-23 — Post-generation prompt-context sufficiency audit

Audit all 18 adjusted Pilot A tasks after the `rerank` compilation result
revealed that its exact repository signature was not present in the supplied
prompt. Use a four-level rubric: explicit-consistent, inferable-consistent,
partially-conflicting, and underspecified integration types.

Classify 13 tasks as explicit-consistent and three as inferable-consistent.
Retain the already known `set` turn-1 signature conflict. Classify `rerank` as
underspecified because `ScoreFunction.ExactScoreFunction`, `NodesUnsorted`, and
the `GraphSearcher` caller contract are absent from both its instruction and
supplied context.

Because outcomes were known before this audit, do not replace the frozen
primary result or rerun any task. Add two post-generation sensitivity views.
Excluding only the four `rerank` checkpoints changes correctness yield from
24/61 (39.3%) to 24/57 (42.1%). A stricter literal-signature-only view yields
16/44 (36.4%). The conclusion is stable across the 36.4%–42.1% range, and the
24-checkpoint structural pool is unchanged by the clear-case exclusion.

For later model runs, require a literal repository-compatible signature before
generation. Before publication, obtain a second human review of the three
inferable-consistent classifications.

## 2026-09-23 — Pilot A structural extraction complete

Measure 24 eligible, cumulatively correct generated/reference checkpoint pairs
across ten trajectories. Retain a strict literal-signature subgroup of 16 pairs
across eight trajectories. Parse every method with pinned Tree-sitter Java and
independently validate cyclomatic complexity with pinned Lizard; all 48 methods
parse and all 48 complexity values agree.

Use descriptive paired metrics and deterministic 5,000-resample percentile
intervals clustered by trajectory. Median generated overhead is +1 nonblank
source line, 0 cyclomatic complexity, 0 approximate cognitive complexity, 0
nesting depth, and 0 local variables. Intervals are broad and generally include
zero. The strict subgroup gives the same qualitative result.

Conclude that the measurement pipeline is operational and detects strong
task-level heterogeneity, but generic aggregate structural overhead is weak in
this pilot. Keep the final GO/NARROW/PIVOT decision pending the missed-reuse
analysis. If reuse is credible, prefer NARROW over a broad structural-quality
claim.

## 2026-09-24 — Pilot B generation and functional evaluation complete

Close Pilot B batch `pilot-b-20260924T233242Z` after generating all 12 planned
new trajectories and 46 turns: six guardrails-only trajectories followed by
six guardrails-plus-retrieval trajectories. All 12 runs used distinct fresh
Codex sessions. No model response was retried and no test feedback was supplied
during generation. Preserve the one failed pre-model startup trace caused by a
read-only Codex state database under `work/infrastructure-failures`; it did not
produce a model response and does not count as a trajectory retry.

The raw guardrails-only result is 28/58 passing checks and 9/23 cumulatively
correct checkpoints. The raw retrieval result is 39/58 passing checks and
14/23 cumulatively correct checkpoints. Apply the frozen reference-eligibility
exclusions identically to the baseline and both new conditions. The eligible
three-condition results are: baseline 22/44 checks and 10/19 checkpoints;
guardrails only 21/44 and 9/19; and guardrails plus retrieval 32/44 and 14/19.

Guardrails alone show no aggregate functional improvement. The retrieval
increment is concentrated in `diff` (+10 checks and +4 correct checkpoints)
and `addInOrder` (+1 check and +1 correct checkpoint relative to guardrails,
restoring its baseline result). `randomAccessScoreProvider` remains 0/11 on
eligible checks in all three conditions. Treat these as paired exploratory
task outcomes, not a general retrieval effect: the packets were selected after
Pilot A, there is one run per task/condition, and checkpoints are dependent.

Freeze the next analysis step as reuse review of the 23 new eligible correct
checkpoints using the existing R0–R3 rubric. Do not infer successful reuse from
functional correctness alone. Preserve the durable functional summary in
`results/pilot/pilot-b-functional-summary.json` and the interpretation in
`analysis/rq2/pilot-b-functional-findings.md`.

## 2026-09-25 — Pilot B primary reuse review complete

Apply the calibrated R0–R3/C0–C3 rubric to all 23 new functionally correct,
reference-eligible Pilot B checkpoints. The guardrails-only condition contains
five R1 and four R2 checkpoints; all four R2 observations are the four eligible
`nodeArrayMerge` turns and remain C1. The retrieval condition contains 14 R1
checkpoints and no R2/R3 observation; 13 are C3 and the turn-1
`loadDocuments` standard-library case is C0.

Use paired transitions rather than comparing unequal condition denominators.
Among the nine checkpoints correct in both new conditions, five remain R1 and
four `nodeArrayMerge` checkpoints change from R2/C1 to R1/C3. Functional
correctness is constant for this four-turn trajectory, isolating a change in
reuse path: direct field mutation under absent context becomes consistent use
of the explicitly retrieved `addInOrder()` abstraction. Relative to the
existing baseline, `addInOrder` turn 1 also changes R3/C2 to R1/C3. The four
retrieval-only correct `diff` checkpoints are R1/C3 and consistently delegate
to `ConstraintAnalysis.diff(...)`.

Exclude `randomAccessScoreProvider` from the reuse denominator because no new
checkpoint compiles. Diagnose the shared failure as a retrieval-coverage gap:
the packet exposes `threadLocalSupplier()` but omits
`DefaultSearchScoreProvider.exact(...)`, and the model invents the nonexistent
`SearchScoreProvider.exact(...)` in every turn. This shows that partial context
can be used yet remain insufficient for repository integration.

Freeze the paper-facing interpretation as targeted mechanism evidence, not a
general retrieval effect. The packets were outcome-informed, there is one run
per task/condition, checkpoints are dependent, and the Pilot B primary analyst
knew the condition. Preserve the review in
`data/processed/pilot-b-reuse-review.json`, its validated summary in
`results/pilot/pilot-b-reuse-summary.json`, and the narrative findings in
`analysis/rq2/pilot-b-reuse-findings.md`.

## 2026-09-26 — Pilot B focused independent validation frozen

Freeze a ten-pair independent-review subset for the new Pilot B reuse labels.
Include all nine checkpoints that are cumulatively correct in both new
conditions: `loadDocuments` turn 1, `addInOrder` turn 2, `ensureCapacity` turns
1–3, and `nodeArrayMerge` turns 1–4. Add the baseline-versus-retrieval
`addInOrder` turn-1 contrast because it is the clearest Pilot A/Pilot B change
from independently rebuilding growth policy to using explicit repository APIs.

Randomize A/B orientation with five retrieval implementations in A and five in
B. Conceal condition names and the mapping, but expose each variant's exact
checkpoint prompt because context availability is itself a reviewed construct.
This is therefore analyst-label blinding, not an attempt to hide observable
prompt-treatment content. Use the existing R0–R3/C0–C3 rubric, the standardized
neutral Case Guide, and the same evidence/maintenance/confidence fields used in
Pilot A.

All 20 selected implementations must be cumulatively functionally correct.
Preserve the blank review workbook checksum before distribution, keep the
mapping in a separate concealed key, and do not reveal primary labels or
analysis summaries before submission. Treat the returned agreement statistics
as descriptive reliability evidence for this purposive sample, not as an
independent effect estimate.

## 2026-09-26 — Pilot B independent review adjudicated

Preserve the returned workbook unchanged as
`outputs/pilot-b-reuse-independent-review/pilot-b-reuse-blinded-review-completed.xlsx`.
Extract all 20 Review rows to a separate CSV, record the workbook hash, and
report agreement before adjudication: 19/20 exact R0–R3 agreement (linearly
weighted κ = 0.903), 20/20 binary missed-reuse agreement, and 19/20 exact
C0–C3 agreement (linearly weighted κ = 0.953).

Adjudicate `PB-RV-106 B` from primary R2/C1 and reviewer R3/C1 to final R3/C1.
The implementation completely bypasses `addInOrder()` and directly manages the
paired arrays and size; `System.arraycopy()` is a low-level mechanism, not
partial reuse of the relevant insertion abstraction. Later `nodeArrayMerge`
turns remain R2 because they reuse `IntHashSet` while duplicating insertion.

Retain `PB-RV-110 B` at R3/C2 rather than the returned R3/C1. The supplied
`ArrayUtil` import is an indirect cue toward the array-growth abstraction even
though `growArrays()` is absent. The same reviewer previously labeled this
identical Pilot A implementation C2, so treat the disagreement as C1/C2
boundary instability; it does not affect the missed-reuse conclusion.

Use trajectory lineage as the primary inferential unit. Among four clean
guardrails/retrieval paired lineages, `nodeArrayMerge` improves from the
guardrails sequence R3/R2/R2/R2 to R1/R1/R1/R1, while `loadDocuments`, the
shared `addInOrder` turn, and `ensureCapacity` remain appropriately reused.
Treat turns as dependent repeated observations. Preserve the primary review,
independent responses, pre-adjudication agreement, adjudication, adjudicated
review, and final summary as separate artifacts.

## 2026-09-26 — Pilot A cross-pilot reuse-label consistency correction

Correct baseline `nodeArrayMerge` turn 1 from R2/C1 to R3/C1. The Pilot A
implementation is substantively equivalent to the independently adjudicated
Pilot B guardrails implementation: both bypass `addInOrder()` and directly
manage nodes, scores, size, and insertion-related capacity consequences.
`System.arraycopy()` is a low-level copy mechanism and is not partial reuse of
the relevant repository insertion abstraction.

Record the prior and corrected labels in
`results/pilot/pilot-a-reuse-consistency-correction.json`, regenerate all
paper-facing summaries, and retain the original label in Git history. This
changes only subtype counts: Pilot A becomes R0=0, R1=13, R2=7, R3=4. The 11
missed-reuse checkpoints, four affected trajectories, context labels, reviewer
agreement, and narrow mechanism claim are unchanged.

## 2026-09-26 — Industry expert practical-validation package frozen

Use a six-case blinded A/B workbook to test practical significance rather than
asking industry experts to repeat the R0–R3/C0–C3 coding. Collect merge
preference, approval decisions, repository-fit and maintainability ratings,
duplicated-behavior judgment, future-change risk, confidence, and a short
rationale.

Include three positive/persistence contrasts and three appropriate-reuse or
no-material-difference controls. Give both variants the same repository context,
balance the retrieved implementation between A and B, and conceal treatment
names, run identifiers, prior labels, and findings until all planned responses
are frozen. Treat the two `nodeArrayMerge` checkpoints as dependent observations.

Require unaided human judgment for the primary analysis. Do not recommend or
allow an LLM/AI assistant for scoring or rationales; record and exclude any
AI-assisted submission from the primary result. Target five reviewers and
accept a minimum of three for exploratory reporting. Preserve each returned
workbook unchanged and record its SHA-256 before extraction.

## 2026-09-27 — Pilot C cross-repository replication frozen

Freeze a 12-trajectory replication before model contact: two public SR-Eval
tasks, two conditions, and three independent fresh sessions per cell. Select
`loadDocumentsRecursively` (`langchain4j`, hash
`3ac2084e8f23beb3709c38d6`) and `merge` (`spring-ai`, hash
`0fa49588ebdc16e8fd289f95`). This moves the mechanism check outside JVector
and adds repeated runs without introducing employer artifacts.

Both reference trajectories passed every cumulative smoke check (six of six)
in the pinned Java environment. The LangChain4j natural slice contains an
exact helper call but not the helper declaration or its skip-on-failure
contract. The Spring AI slice exposes the cache field but not the three
conversion/reflection helper declarations, giving a stronger latent-reuse
case. Preserve this visibility difference in interpretation rather than
collapsing both tasks into one context class.

Use the existing frozen guardrail text in both conditions. Add only the frozen
task-specific declaration-and-contract packet in the retrieval condition.
Use GPT-5.6 Sol, High reasoning, Auto off, Codex CLI 0.153.0, a fresh empty
read-only session for every run, no web search, no test feedback, and no retry
after model contact. Store repetition explicitly under run-record schema v3.
Treat turns as dependent and the three sessions as repeated task-level draws;
do not present the 24 checkpoints as independent samples or a broad causal
estimate.

## 2026-09-27 — Pilot C generation and functional evaluation complete

Close batch `pilot-c-20260927T143502Z` after all 12 planned trajectories and
24 turns completed. Preserve the one failed CLI startup separately as a
pre-contact infrastructure trace; it did not initialize a model session and
is not a model retry. No generation received test feedback or a retry after
model contact.

The functional gate passes 18/36 cumulative test executions and 12/24
checkpoints. All 12 LangChain4j checkpoints are cumulatively correct; all 12
Spring AI checkpoints are ineligible. The Spring failures split into four
compilation checkpoints, four repository-style/checkstyle checkpoints, and
four exact behavioral-contract checkpoints. Do not pool these mechanisms as a
single generic failure mode.

All 12 eligible LangChain4j checkpoints reuse the repository stream helper
(R1) under both conditions, producing a ceiling and no identifiable retrieval
increment. For the functionally ineligible Spring AI checkpoints, full use of
all four supplied repository symbols increases from 1/6 under guardrails to
6/6 under retrieval. Treat this only as diagnostic API-uptake evidence: the
primary functional gate excludes these checkpoints from the reuse result.

The defensible Pilot C conclusion is therefore narrow. Explicit API context
can change which repository symbols the model uses, but visibility alone does
not guarantee functionally correct repository fit. One replicated task is a
reuse ceiling and the other has zero eligible checkpoints, so Pilot C does not
support a broad cross-repository causal claim.

## 2026-10-03 — Industry-expert recruitment closed and decoded

Close recruitment at four complete reviewers after satisfying the
preregistered exploratory minimum of three; record that the target of five was
not reached. The author converted the returned spreadsheet files into Apple
Numbers working copies because Microsoft Excel was unavailable on the author's
Mac; these were format conversions, not reviewer resubmissions. Preserve the
original returns separately in their received formats, and freeze the working
copies' SHA-256 hashes in `industry-expert-review-intake-frozen.json` before
opening the concealed A/B key. All four reviewers had substantial
software-development experience specializing in Java, consented, completed all
six cases with rationales, and reported no AI assistance after being instructed
not to use AI.

Report only descriptive evidence. In the three preselected reuse-sensitive
contrasts, all four reviewers preferred the retrieval-supported implementation
in every case (12/12 paired judgments), approved it in all 12 judgments, and
gave it higher repository-fit and maintainability scores in all 12; both median
paired differences are +2. Preserve the dependence warning: IE-RV-104 and
IE-RV-105 are checkpoints from the same `nodeArrayMerge` lineage.

Use the controls as calibration rather than pooling every case into a general
effect estimate. The comparator was preferred by 3/4 reviewers in evolved
control IE-RV-103, showing that reviewers did not uniformly select the decoded
retrieval arm. Do not compute population-level significance or claim
representativeness from this convenience sample.

## 2026-10-03 — Practitioner ethics disclosure documented

Record that all four practitioners received written instructions stating that
their anonymized ratings, broad experience categories, and rationales could be
reported in a research paper or artifact; all four recorded consent. They could
stop before returning the workbook. Participation was voluntary. Compensation
was offered for their time, all four declined it, and they completed the review
voluntarily. The workbook collected anonymous codes and broad professional
categories but no names, employers, contact information, proprietary code, or
organization-specific information.

The practitioner review was conducted independently and outside an institution
providing an applicable ethics-review body for this work. No formal
institutional review or exemption determination was obtained before
recruitment. State this directly in the paper; do not claim that the study was
IRB-approved or IRB-exempt. Preserve a permanent ethics record and ask the
SANER Industrial Track chairs whether additional disclosure is required.

## 2026-12-13 — Public evidence navigation and verification audit

The December replication is published separately from the exploratory evidence.
The public release note at `docs/public-release-history.md` distinguishes the
collections, explains filtered history and historical corrections, and clarifies
that predeclared protocols were version-controlled rather than externally
preregistered. Updated verification checks both released collections. No
experimental records or classifications were changed by this maintenance.
