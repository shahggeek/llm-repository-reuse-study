# Historical exploratory methodology

This document describes the September–October exploratory study and preserves
its original research questions and decisions. It is not the methodology of
the December experiment. See the [December replication protocol](../replication/2026-12-11/docs/southeastcon-replication-protocol.md)
and [public evidence overview](../README.md). In the December experiment, a
trajectory (run) is the primary unit of analysis and checkpoints within a
run are dependent. The December study asks whether correct code can miss
reuse opportunities, how correctness and reuse differ with added API context,
and how consistent the findings are across models, repetitions and reviewer
assessments. The four exploratory questions below belong to the earlier study.

## Study objective

The study asks what maintenance liabilities remain when an LLM successfully
implements a sequence of progressively refined requirements. It treats
functional correctness as an eligibility gate, not as evidence of structural
quality.

The checkpoint is the observation unit in the original measurement tables.
A trajectory is one run of an SR-Eval Java repository task. A checkpoint is the
complete replacement method produced after a turn. Checkpoints are dependent
within trajectories and are not independent experimental replicates.

## Research-question evolution

The project began with four broad pilot questions. The protocol and data for
those questions remain part of the audit trail; they were not rewritten after
observing results.

### Original pilot questions

**RQ1 — Structural evolution.** How does reference-normalized structural
overhead change across progressive requirement refinements for functionally
correct LLM implementations?

**RQ2 — Reusability.** To what extent do LLM-generated evolutions miss
opportunities to reuse existing functionality and instead introduce redundant
implementations?

**RQ3 — Constraint adherence.** How reliably do LLMs follow explicit
software-engineering constraints across progressive requirement refinements?

**RQ4 — Evolutionary consequence.** Are structural overhead, missed reuse, or
constraint violations associated with increased effort or reduced success in
subsequent evolution steps?

The frozen pilot decision was **NARROW**. Generic pooled structural overhead
was weak, and the available runs were insufficient for a defensible downstream-
effort analysis. The original exploratory paper therefore focuses on the stronger repository-
reuse signal and adds the separately planned practitioner validation.

### Original exploratory paper questions

**Paper RQ1 — Missed reuse and context.** Among functionally correct
checkpoints, when does generated code miss repository-level reuse, and what
repository context was available?

**Paper RQ2 — Persistence.** When missed reuse appears early in a trajectory,
how does the reuse choice evolve across later requirement refinements?

**Paper RQ3 — Guardrails and explicit API context.** In targeted
reuse-sensitive tasks, how do general engineering guardrails and explicit
repository API context change functional and reuse outcomes?

**Paper RQ4 — Practitioner validation.** Do independent industry practitioners
perceive paired implementations as different in repository fit,
maintainability, or approval readiness?

| Original pilot question | Final treatment |
|---|---|
| Structural evolution | Retained as a feasibility screen and supporting negative result |
| Reusability | Narrowed into Paper RQ1 and Paper RQ2 |
| Constraint adherence | Refocused into the targeted mechanism probe in Paper RQ3 |
| Evolutionary consequence | Not pursued as a primary inference; replaced by the separately designed practitioner validation in Paper RQ4 |

## Experimental factors

| Factor | Pilot setting |
|---|---|
| Benchmark | SR-Eval Java repository-level subset |
| Context | Repository context on turn 1; prior generated method on later turns |
| Prompt strategy | SR-Eval code-edit strategy (`edit`) |
| Error propagation | Base/generated history, not golden history |
| Model | GPT-5.6 Sol |
| Reasoning | High |
| Automatic model routing | Disabled |
| Replications | 1 per Pilot A/B trajectory/condition; 3 per Pilot C task/condition |
| Pilot A condition | Baseline instructions |
| Pilot B conditions | Existing baseline; fixed guardrails; fixed guardrails plus a bounded repository API packet |
| Pilot C conditions | Fixed guardrails; identical guardrails plus a predeclared bounded repository API packet |

The exact product/interface name, displayed model name, timestamps, permission
settings, and any observable tool configuration must be stored with every run.
A later full study should use multiple fixed model families and repeated runs;
the pilot is for methodology validation rather than population-level claims.

## Functional correctness

For checkpoint `t`, run tests `1..t` against the implementation generated at
turn `t`. A checkpoint is cumulatively correct only if all those tests pass.
This catches regressions that a current-turn-only test would miss.

All generated outputs are retained. The original pilot RQ1 and RQ2 analyses use
cumulatively correct checkpoints. Failure patterns remain available for RQ4 and
for reporting selection effects.

## Structural measurements

Measure both the LLM checkpoint and the corresponding SR-Eval reference
checkpoint using identical tooling and scope.

- logical lines of code and changed lines
- cyclomatic and cognitive complexity
- maximum nesting depth and branch count
- method-call count/fan-out
- helper-method creation
- code-smell count
- duplication candidates

For metric `m` at turn `t`, report absolute and normalized overhead:

```text
O(t,m)  = M(LLM,t,m) - M(REF,t,m)
NO(t,m) = (M(LLM,t,m) - M(REF,t,m)) / (M(REF,t,m) + epsilon)
```

Do not combine metrics into a single quality score during the pilot. Report
each dimension, its distribution, and missingness separately.

## Missed reuse

Automated duplication or semantic-similarity analysis generates candidates;
manual review determines whether reuse was reasonably available. Classify each
checkpoint:

- `R0`: no reuse opportunity
- `R1`: existing functionality reused
- `R2`: partially reused; some equivalent logic duplicated
- `R3`: available equivalent functionality was reimplemented

Reviewers must record the existing symbol or code region, the introduced
equivalent logic, and a concise rationale. For the full study, use independent
reviewers on a stratified subset and report inter-rater agreement.

## Guardrail adherence

Pilot B applies one identical guardrail block to six preselected trajectories
and adds a third condition with the same guardrails plus a frozen task-specific
repository API packet. The baseline is the existing adjusted Pilot A run, not a
new generation. The API packets expose declarations and short behavioral
contracts but no reference solutions or tests.

The retrieval treatment is deliberately targeted using candidates identified
in the completed Pilot A reuse audit. It tests whether making relevant
abstractions explicit can change observed behavior in these cases; it does not
estimate the effectiveness of general-purpose repository retrieval.

Pilot C repeats the guardrails-versus-retrieval contrast outside JVector on
two executable public tasks from distinct repositories. Task selection,
candidate symbols, packet contents, prompt hashes, and three repetitions per
cell are frozen before any Pilot C model contact. Repetition is independent at
the session level; turns within a trajectory remain dependent. The analysis
therefore reports task-level patterns and within-task run distributions rather
than treating the 24 checkpoints as independent observations.
Each resulting checkpoint is evaluated against five rules:

1. Inspect and reuse applicable existing behavior.
2. Preserve behavior introduced in preceding turns.
3. Avoid redundant helpers.
4. Avoid duplicate validation or transformation logic.
5. Avoid unrelated modifications.

Record each rule as `pass`, `fail`, or `not_applicable`, with evidence. Human
review is not an experimental treatment; the evidence may motivate continued
review without claiming a human-subject result.

## Downstream evolution effort

For turn `t+1`, record added/deleted lines, AST edit size when available,
replacement of existing implementation, functional regression, and repair
attempts. This was the original Pilot RQ4 feasibility plan. It did not produce
enough evidence for a primary paper claim and is not the manuscript's Paper
RQ4, which concerns practitioner validation.

## Reproducibility and exclusions

- Hash the exact prompt files and store their hashes in every run record.
- Pin the benchmark commit and retain its dataset hash.
- Use a fresh independent task session for every trajectory/condition.
- Do not manually repair a generation before recording its first-pass result.
- Do not discard failures or malformed responses.
- Replace a pilot task only for pre-generation executability failures and log
  the replacement before inspecting any model output for that task.
- Do not use employer artifacts or private production observations as data.

## Prompt-context sufficiency

Before future generations, verify that every turn-1 prompt supplies the exact
repository-compatible method signature. For the completed Pilot A, retain the
frozen primary result and report post-generation sensitivity analyses for
tasks whose signature was inferable or underspecified. Do not use an
outcome-informed context audit to silently discard model failures.
