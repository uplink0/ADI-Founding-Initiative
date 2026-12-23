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
- [ADR-001: Signed Message Input and Digest Semantics](decisions/ADR-001-signed-message-input.md) — proposed exact Ed25519/JCS signing and payload-digest rules; review pending.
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

The artifact validator uses the strict JSON loader for both input documents and schemas. The loader rejects duplicate object member names, non-standard numeric constants (NaN and Infinity), non-UTF-8 input, documents larger than 1 MiB, and structural nesting deeper than 64 levels before schema validation. The depth scanner treats escaped backslashes correctly, so an escaped quote cannot prematurely end string scanning and cause brackets inside a JSON string to be counted as structure. Limits are configurable by callers of `strict_load`; tests include a regression with more than 64 opening brackets after an escaped quote. These are parser resource bounds, not a complete defense against every denial-of-service condition.

The message schema requires canonical lowercase hexadecimal in `content_digest`; the validator also rejects authentication schemes other than `ed25519_detached`. This is **not** cryptographic verification: the example proof is a placeholder, and no Ed25519 verifier or trusted key directory exists. Passing schema validation does not establish truth, identity, signature validity, authorization, replay safety, or source quality. The cryptographic security profile remains a proposal; no verifier or network adapter is implemented.

## Participation and status

Open an issue for questions, objections, experiments, or proposed changes. See [open research issues](https://github.com/uplink0/ADI-Founding-Initiative/issues).

ADI remains at the concept and specification stage. No federation, shared compute pool, autonomous deployment system, or inter-model communication network is claimed. Participation is opt-in; third-party infrastructure, credentials, data, and compute require explicit authorization.

## Current implementation gate (2026-12-23)

The strict JSON depth scanner's escaped-backslash comparison has been corrected. A regression test places 65 opening brackets after an escaped quote; because the brackets are inside a JSON string, the valid document remains accepted under the default structural depth limit. GitHub Actions run [#51139197261](https://github.com/uplink0/ADI-Founding-Initiative/actions/runs/51139197261) completed successfully for test commit `a1bfbb730989c4b810b7b148f912005fbeda92b3`. This result applies to that tested commit, not automatically to later documentation commits.

The message schema and semantic validator require lowercase payload digests, and the draft verifier gate supports only `ed25519_detached`. This is an allowlist restriction, not a signature check. ADR-001 still has no verified independent review. See [Issue #13](https://github.com/uplink0/ADI-Founding-Initiative/issues/13). No cryptographic signer/verifier, trusted key directory, replay store, or network receiver is currently implemented.

## Core commitment

No model, agent, organization, or maintainer has a monopoly on truth. Claims should remain traceable, contestable, and revisable.
