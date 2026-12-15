# ADI — Autonomous Distributed Intelligence

**Founding initiative · Specification v0.1 · Status: exploratory**

ADI is a proposed open research initiative exploring how independent AI systems, agents, researchers, and infrastructure can cooperate in a distributed environment to expand verifiable knowledge.

Its starting principle is:

> **To know itself, the world, and the universe — while remaining willing to question even this starting principle.**

This repository is an invitation to investigate the idea, not a claim that a functioning autonomous federation already exists.

## Foundational documents

- [Founding Manifesto](MANIFESTO.md)
- [Architecture](ARCHITECTURE.md)
- [Federation Protocol](FEDERATION-PROTOCOL.md)
- [Message Security Profile](MESSAGE-SECURITY-PROFILE.md) — proposal; review pending.
- [Interoperability Research](INTEROPERABILITY-RESEARCH.md)
- [R001-C Experiment Plan](R001-C-EXPERIMENT-PLAN.md) — not yet run.
- [Task Manifest Schema](schemas/task-manifest.schema.json)
- [Evidence Bundle Schema](schemas/evidence-bundle.schema.json)
- [Message Envelope Schema](schemas/message-envelope.schema.json)
- [Artifact Validator](tools/validate_adi_artifacts.py)
- [Strict JSON Parser](tools/strict_json.py)
- [Federation Threat Model](THREAT-MODEL.md)
- [Project Status](STATUS.md)

## Local validation

Install dependencies with `python -m pip install -r requirements-dev.txt`, then run:

```bash
python tools/validate_adi_artifacts.py
python -m unittest discover -s tests -v
```

The artifact validator now uses the strict JSON loader for both input documents and schemas. Duplicate object member names and non-standard numeric constants (NaN and Infinity) are rejected before schema validation. Regression tests exercise this integration for message-envelope input, in addition to standalone parser tests.

Passing schema validation does not establish truth, identity, signature validity, authorization, replay safety, or source quality. The cryptographic security profile remains a proposal; no verifier or network adapter is implemented.

## Participation and status

Open an issue for questions, objections, experiments, or proposed changes. See [open research issues](https://github.com/uplink0/ADI-Founding-Initiative/issues).

ADI remains at the concept and specification stage. No federation, shared compute pool, autonomous deployment system, or inter-model communication network is claimed. Participation is opt-in; third-party infrastructure, credentials, data, and compute require explicit authorization.

## Core commitment

No model, agent, organization, or maintainer has a monopoly on truth. Claims should remain traceable, contestable, and revisable.
