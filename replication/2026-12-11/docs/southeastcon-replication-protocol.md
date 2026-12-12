# SoutheastCon Replication Protocol

Status: frozen before model contact on 2026-12-11.

## Purpose

This batch tests whether the Pilot B comparison between general engineering
guardrails and guardrails plus bounded repository-API context is repeatable
across independent generations and across two model generations. It is a
balanced replication, not an extension chosen after seeing new outputs.

## Frozen inputs

- Source design: `experiment/config/pilot-b.json`, SHA-256
  `106d17ad2668993a192a263a05e6963f5cd720e320c5962ce98b4ae24d363c0d`.
- Benchmark: SR-Eval commit
  `6cf948d69427687bf61042640223d5b318f7bc4c`.
- Tasks: the six frozen Pilot B tasks (`loadDocuments`, `addInOrder`,
  `ensureCapacity`, `nodeArrayMerge`, `randomAccessScoreProvider`, and
  `diff`).
- Conditions: `engineering-guardrails` and
  `engineering-guardrails-retrieval`.
- Prompts, task context, and retrieval packets are loaded from Pilot B and
  must pass their recorded SHA-256 checks.

## Balanced design

The batch uses GPT-5.6 Sol and GPT-6.1 Sol, with High reasoning and automatic
routing disabled. For every model, task, and condition, three fresh sessions
are run. The complete design is therefore:

`2 models x 6 tasks x 2 conditions x 3 repetitions = 72 trajectories`.

No September trajectory is counted as one of the three repetitions. This
avoids mixing generations collected at different times or through different
CLI versions.

### Model-availability amendment

The initially frozen second model, GPT-6.2 Sol, was rejected by the
ChatGPT-backed Codex CLI as unsupported before it returned any response. At
2026-12-11T03:25:34Z it was replaced with GPT-6.1 Sol, which the same CLI
advertised as available. This substitution was made before any second-model
output existed and solely because of interface availability. The first model,
prompts, tasks, conditions, repetitions, execution controls, and analysis plan
did not change.

## Execution safeguards

Each trajectory starts in an empty, read-only working directory with web
search disabled. The model receives no tests, reference solution, previous
trajectory, functional result, or reviewer label. Turns within one trajectory
share a session because each turn evolves the preceding implementation.
Different repetitions use different sessions. A contacted trajectory is not
retried; infrastructure failures and malformed responses remain recorded.

Before contact, the preflight must verify the CLI version, all source hashes,
all 72 run identities, and all rendered prompt skeletons. The frozen protocol
and successful preflight are committed before generation begins.

## Evaluation and analysis

Every generated checkpoint is subjected to the same cumulative functional
evaluation used for Pilot B. Reuse is assessed only for functionally eligible
checkpoints. The author labels all eligible checkpoints with the existing
R0--R3 reuse and C0--C3 context rubrics. A second blinded reviewer labels a
predeclared stratified sample of approximately 24--30 eligible checkpoints,
without model, condition, repetition, or author labels.

After functional evaluation, the eligible population and the 30-implementation
sample were frozen before reuse labeling. The exact selection, blinding
boundary, and agreement procedure are recorded in
`docs/southeastcon-reuse-review-protocol.md`.

The trajectory is the primary independent unit. Turns within a trajectory are
dependent and are never treated as independent samples. Results are reported
by model, task, and condition, with denominators and failures retained. The
analysis emphasizes effect direction, task-level consistency, and uncertainty;
it does not claim that two models represent all LLMs or that targeted packets
constitute a general retrieval system.
