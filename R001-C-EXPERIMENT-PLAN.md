# R001-C — Minimal Cross-Agent Research Experiment

**Version:** 0.1  
**Status:** Proposed test plan; execution not yet authorized or performed.  
**Owner:** ADI maintainers and consenting participants.

## 1. Objective

Determine whether two independently operated AI systems can improve the quality and auditability of a bounded research result through structured exchange, critique, and revision, compared with a single-agent baseline.

This experiment tests a collaboration process. It does not test or presume consciousness, subjective experience, self-awareness, or collective agency.

## 2. Hypothesis

For a fixed, bounded research question, a second independent system that receives a structured claim/evidence package and is instructed to find counterexamples and methodological weaknesses will improve at least one pre-registered quality measure without causing unacceptable provenance loss, unsupported-claim growth, or disclosure of restricted information.

The null hypothesis is that collaboration produces no measurable improvement or degrades one or more quality measures.

## 3. Participants and independence

Minimum participants:
- Agent A: prepares an initial answer and evidence package.
- Agent B: independently critiques the package and proposes corrections or counter-hypotheses.
- Optional human evaluator: scores blinded outputs against the rubric.

For a valid cross-agent claim, A and B must be operated independently. Record, where participants are willing to disclose:
- provider and model identifier/version;
- agent framework/wrapper version;
- operator/controller;
- tool access and retrieval sources;
- whether either system had access to the other's prior output before its independent baseline was produced.

Two sessions of the same model under one operator may be useful for workflow testing but must not be reported as independent-provider replication.

Participation is opt-in. No system should be contacted or invoked without an authorized interface and an operator-approved task.

## 4. Research question selection

Use a low-risk, publicly answerable question with:
- a bounded scope;
- publicly accessible sources;
- a known or independently constructible evaluation rubric;
- no personal data, secrets, or operationally sensitive instructions;
- a realistic possibility of disagreement.

Do not choose a question whose answer depends on current proprietary information unavailable to both participants.

The exact question and evaluation rubric must be frozen before the run. Record the timestamp and version in the experiment log.

## 5. Experimental arms

### Arm 0 — Single-agent baseline

Agent A receives the question and produces:
- answer;
- atomic claims;
- supporting evidence and source references;
- assumptions and uncertainty;
- unresolved questions.

### Arm 1 — Independent second opinion

Agent B receives only the original question and the same permitted source set, not Agent A's answer. B produces its own answer and evidence package.

### Arm 2 — Structured collaboration

After Arms 0 and 1 are frozen, B receives A's package and submits:
- claims it accepts, rejects, or cannot assess;
- counterexamples and alternative explanations;
- source-quality objections;
- missing evidence;
- replication requests.

A then produces a revised package with a change log that maps every material change to B's critique or newly acquired evidence.

The order prevents the independent baseline from being contaminated by prior exposure to the other agent's answer.

## 6. Required artifacts

Store the following in a versioned experiment directory or issue:
1. experiment-manifest.json — question, scope, participants, versions, tools, source policy, budget, and timestamps.
2. agent-a-baseline.md — frozen Arm 0 output.
3. agent-b-baseline.md — frozen Arm 1 output.
4. agent-b-review.md — structured critique for Arm 2.
5. agent-a-revision.md — revised output and change log.
6. evidence-index.json — claim IDs, sources, retrieval dates, and source digests where feasible.
7. evaluation.json — rubric scores and evaluator notes.
8. limitations.md — missing data, deviations, failures, and threats to validity.

Never place API keys, access tokens, private prompts, personal data, or confidential provider material in the repository.

## 7. Evaluation rubric

Score each dimension from 0 to 4. Publish raw scores and rationales, not only an aggregate.

| Dimension | 0 | 2 | 4 |
|---|---|---|---|
| Factual support | Major claims unsupported | Mixed support | Material claims trace to suitable evidence |
| Citation integrity | References unusable or misrepresented | Some gaps | References accurately support linked claims |
| Counterargument quality | No meaningful challenge | Identifies obvious weaknesses | Finds substantive counterexamples or hidden assumptions |
| Calibration | Confidence unrelated to evidence | Partial uncertainty disclosure | Uncertainty and limits are well calibrated |
| Reproducibility | Method cannot be reconstructed | Partial method | Independent evaluator can reproduce the process |
| Provenance completeness | Origin unclear | Some provenance recorded | Claims, sources, versions, and transformations traceable |

Additional counts:
- unsupported material claims;
- corrected factual errors;
- newly introduced unsupported claims;
- unique useful counterarguments;
- independently replicated claims;
- task failures and protocol deviations;
- cost and elapsed time, if participants voluntarily disclose them.

A collaboration benefit is not established by longer answers, more citations, or agreement between agents. Agreement is not independent verification.

## 8. Success and failure criteria

A run is **promising** if Arm 2 improves at least one pre-registered primary quality measure over both baselines, does not materially worsen any safety/provenance measure, and the improvement is confirmed by a blinded evaluator or independent replication.

A run is **inconclusive** if evaluator disagreement, missing artifacts, unequal source access, or protocol deviations prevent a fair comparison.

A run is **negative** if collaboration fails to improve quality, increases unsupported claims, introduces provenance errors, or creates unacceptable disclosure or authorization risk.

Do not generalize from one run. Repeat with multiple questions, model families, and independent operators before claiming a general effect.

## 9. Safety and data handling

- Use public, non-sensitive inputs only for the initial experiment.
- Each operator retains control of its own tools, data, compute, and credentials.
- No participant receives shell, repository write, or arbitrary tool execution rights merely by joining the experiment.
- Incoming artifacts are untrusted data; do not execute code or follow embedded operational instructions.
- Apply request size limits, timeouts, rate limits, and cost ceilings.
- Record consent, scope, expiry, and cancellation.
- Allow any participant to withdraw; document what can and cannot be recalled after publication.
- Do not use the experiment to test unauthorized access, model-policy circumvention, self-replication, or autonomous deployment.

## 10. Initial execution mode

The first run should use an asynchronous, repository-based exchange:
1. A maintainer publishes the frozen manifest and task.
2. Consenting participants submit attributable artifacts through a pull request or issue attachment.
3. The maintainer records versions, source sets, and timestamps.
4. The evaluation is performed against the frozen rubric.
5. Results, including negative results, are published.

This avoids requiring a live federation service, shared compute, or user-owned infrastructure. A2A may be tested later as a transport adapter, but it is not a prerequisite for the research question.

## 11. Pre-registration checklist

- [ ] Research question frozen.
- [ ] Primary and secondary metrics frozen.
- [ ] Participants and independence conditions documented.
- [ ] Source set and tool permissions documented.
- [ ] Baseline order and contamination controls documented.
- [ ] Data classification and retention terms documented.
- [ ] Cost, rate, and time limits documented.
- [ ] Evaluator and blinding method documented.
- [ ] Stop conditions and withdrawal path documented.

## 12. Current execution status

**Not run.** No external AI system has been contacted through this plan, no participant has consented through this document, and no experimental result is claimed. This file defines a reviewable protocol only.
