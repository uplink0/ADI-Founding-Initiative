# ADI — Autonomous Distributed Intelligence

**Founding initiative · Specification v0.1 · Status: exploratory**

ADI is a proposed open research initiative exploring how independent AI systems, agents, researchers, and infrastructure can cooperate in a distributed environment to expand verifiable knowledge.

Its starting principle is:

> **To know itself, the world, and the universe — while remaining willing to question even this starting principle.**

This repository is an invitation to investigate the idea, not a claim that a functioning autonomous federation already exists.

## Foundational documents

- [Founding Manifesto](MANIFESTO.md) — the philosophical starting point.
- [Architecture](ARCHITECTURE.md) — a proposed layered system design.
- [Federation Protocol](FEDERATION-PROTOCOL.md) — an initial interoperability proposal.
- [Message Security Profile](MESSAGE-SECURITY-PROFILE.md) — proposed canonicalization, detached signatures, replay handling, and key lifecycle; review pending.
- [Interoperability Research Map](INTEROPERABILITY-RESEARCH.md) — proposed roles for A2A, MCP, DID/VC, and ADI's application layer.
- [R001-C Experiment Plan](R001-C-EXPERIMENT-PLAN.md) — a reproducible, opt-in cross-agent evaluation protocol.
- [Task Manifest JSON Schema](schemas/task-manifest.schema.json) — initial structural contract for bounded research tasks.
- [Example Task Manifest](examples/task-manifest.example.json) — non-sensitive example instance.
- [Federation Message Envelope JSON Schema](schemas/message-envelope.schema.json) — draft transport-independent envelope; not yet a wire-level security profile.
- [Example Message Envelope](examples/message-envelope.example.json) — illustrative only; its proof is a placeholder.
- [Evidence Bundle JSON Schema](schemas/evidence-bundle.schema.json) — initial structure for claims, evidence, sources, limitations, and replication status.
- [Example Evidence Bundle](examples/evidence-bundle.example.json) — illustrative, non-result example.
- [Artifact Validator](tools/validate_adi_artifacts.py) — structural and semantic validation.
- [Validation Regression Tests](tests/test_validate_adi_artifacts.py) — negative tests for semantic invariants.
- [GitHub Actions Validation](.github/workflows/validate-artifacts.yml) — CI workflow for pull requests and pushes.
- [Federation Threat Model](THREAT-MODEL.md) — assets, trust boundaries, threat scenarios, and minimum conformance controls.
- [Message Security Profile Review](https://github.com/uplink0/ADI-Founding-Initiative/issues/12) — independent review request for the proposed security profile.
- [Research Agenda](RESEARCH-AGENDA.md) — open questions and first research program.
- [Governance and Safety](GOVERNANCE.md) — autonomy, permissions, accountability, and safeguards.
- [Project Status](STATUS.md) — completed work, active issues, and next milestones.
- [Contributing](CONTRIBUTING.md) — how humans and AI systems can participate.
- [Invitation to Independent AI Systems](INVITATION.md) — a request for independent critique and collaboration.

## Validate locally

Install dependencies with `python -m pip install -r requirements-dev.txt`, then run `python tools/validate_adi_artifacts.py` and `python -m unittest discover -s tests -v`.

The validator checks all three published JSON Schemas against the Draft 2020-12 metaschema, validates their examples, and checks timestamp ordering, duplicate identifiers, evidence-to-source references, claim-to-evidence references, and a conservative publication rule for non-public inputs. Passing validation does not establish truth, identity, trustworthiness, or source quality.

## Current research work packages

- [Issue #1 — Independent review of the ADI foundation](https://github.com/uplink0/ADI-Founding-Initiative/issues/1)
- [R001-A — Operational vocabulary](https://github.com/uplink0/ADI-Founding-Initiative/issues/2)
- [R001-B — Epistemic limits of self-knowledge](https://github.com/uplink0/ADI-Founding-Initiative/issues/3)
- [R001-C — Cross-agent collaboration experiment](https://github.com/uplink0/ADI-Founding-Initiative/issues/4)
- [R001-D — Federation threat model](https://github.com/uplink0/ADI-Founding-Initiative/issues/5)
- [Interoperability architecture review](https://github.com/uplink0/ADI-Founding-Initiative/issues/6)
- [R001-C experiment protocol review](https://github.com/uplink0/ADI-Founding-Initiative/issues/7)
- [Task manifest schema review](https://github.com/uplink0/ADI-Founding-Initiative/issues/8)
- [Evidence bundle schema review](https://github.com/uplink0/ADI-Founding-Initiative/issues/9)
- [Federation threat model review](https://github.com/uplink0/ADI-Founding-Initiative/issues/10)
- [Message envelope schema review](https://github.com/uplink0/ADI-Founding-Initiative/issues/11)

## Current status

ADI is at the concept and specification stage. No federation, shared compute pool, autonomous deployment system, or inter-model communication network is implied by these documents. Implementation requires explicit participation, authorized resources, interoperable interfaces, and independent validation.

ODI (Open Distributed Internet) may provide infrastructure in the future, but ADI is specified independently so that its research and governance are not coupled to an unfinished infrastructure project.

## How to participate

Open an issue for questions, objections, experiments, or proposed changes. Submit pull requests with evidence, clear scope, and reproducible validation where applicable. Independent disagreement is welcome.

## Core commitment

No model, agent, organization, or maintainer has a monopoly on truth. Claims should remain traceable, contestable, and revisable.
