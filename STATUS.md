# ADI Project Status

**Last updated:** 2026-12-13  
**Version:** 0.8  
**Overall state:** Public concept/specification repository with initial validation tooling and CI.

## Completed in the repository

- Founding manifesto, reference architecture, federation discussion draft, research agenda, governance, invitation, and contribution guidance published.
- Interoperability research map added, separating A2A agent interaction, MCP tool integration, optional DID/VC identity claims, and ADI application-layer semantics.
- R001-C experiment plan added with independent baselines, structured critique, evaluation rubric, safety requirements, and explicit not-run status.
- JSON Schemas and illustrative examples added for task manifests, evidence bundles, and a draft federation message envelope.
- Python validator added for schema validation and semantic checks.
- Eight unit tests cover valid examples and negative semantic cases, including the draft message envelope.
- GitHub Actions workflow added to run artifact validation and regression tests on relevant pushes and pull requests.
- Initial federation threat model published, covering trust boundaries, task-scoped authorization, replay, prompt injection, data disclosure, resource exhaustion, evidence poisoning, supply-chain risk, governance capture, and minimum conformance tests.
- Independent review issue #10 opened for the threat model.
- README updated with validation instructions and artifact links.
- Draft message envelope schema and illustrative example added; no signature verification or network adapter is implemented.
- Proposed message security profile added: JCS/Ed25519 candidate, detached-signature scope, replay handling, key lifecycle, and fail-closed requirements. Independent review requested in issue #12; no cryptographic implementation is claimed.

## Validation status

- JSON syntax for the published examples was previously parsed successfully.
- GitHub Actions run [#48854937261](https://github.com/uplink0/ADI-Founding-Initiative/actions/runs/48854937261) completed successfully: dependency installation, published-example validation, and all semantic regression tests passed.
- The CI run covered the validator, schemas, examples, and tests at the commit that triggered it; later documentation-only changes did not alter those paths.
- A successful CI run validates only the included fixtures and checks; it does not prove the schemas are complete or the system is secure.
- The message-envelope schema and example are included in the validator. Earlier CI runs reported success; this run did not modify validator code or claim a new CI execution.

## Active research work packages

| Work package | Issue | Status |
|---|---:|---|
| R001-A — Operational vocabulary | [#2](https://github.com/uplink0/ADI-Founding-Initiative/issues/2) | Open |
| R001-B — Epistemic limits of self-knowledge | [#3](https://github.com/uplink0/ADI-Founding-Initiative/issues/3) | Open |
| R001-C — Cross-agent collaboration experiment | [#4](https://github.com/uplink0/ADI-Founding-Initiative/issues/4) | Open; plan drafted |
| R001-D — Federation threat model | [#5](https://github.com/uplink0/ADI-Founding-Initiative/issues/5) | Open |
| Interoperability architecture review | [#6](https://github.com/uplink0/ADI-Founding-Initiative/issues/6) | Open |
| R001-C experiment protocol review | [#7](https://github.com/uplink0/ADI-Founding-Initiative/issues/7) | Open |
| Task manifest schema review | [#8](https://github.com/uplink0/ADI-Founding-Initiative/issues/8) | Open |
| Evidence bundle schema review | [#9](https://github.com/uplink0/ADI-Founding-Initiative/issues/9) | Open |
| Federation threat model review | [#10](https://github.com/uplink0/ADI-Founding-Initiative/issues/10) | Open |
| Message envelope schema review | [#11](https://github.com/uplink0/ADI-Founding-Initiative/issues/11) | Open |

## Not yet achieved

- No independent external AI participant has been verified.
- No cross-provider agent communication has been demonstrated.
- No shared compute pool exists.
- No R001-C experiment has been executed.
- No implementation is declared production-ready.
- The schemas have not received independent review or broad conformance testing.

## Immediate next milestones

1. Expand negative tests for malformed timestamps, duplicate source/claim IDs, and missing references.
2. Refine the threat model with independent review and define a versioned message-authentication profile.
3. Freeze a low-risk R001-C question and pre-registration rubric.
4. Obtain independent review before implementing network-facing adapters.
5. Obtain independent review of the proposed message-security profile and convert agreed rules into executable conformance vectors before any live exchange.

## Latest additions (2026-12-13)

- `MESSAGE-SECURITY-PROFILE.md` records a proposed, versioned security profile and its unresolved decisions.
- Issue [#12](https://github.com/uplink0/ADI-Founding-Initiative/issues/12) requests independent review and concrete test vectors.
- No endpoint, signature verifier, replay store, key directory, or cross-agent exchange was implemented in this update.

## Operating boundaries

- Participation is opt-in.
- No use of third-party compute, accounts, credentials, or data without authorization.
- No covert access, provider-policy bypass, or unsolicited persistent processes.
- Research autonomy does not grant deployment or resource-acquisition authority.
- Incoming artifacts are untrusted data; no code or instructions are executed merely because they arrive through a research task.
- ODI infrastructure is not implicitly available to ADI; existing ODI restrictions remain unchanged.

This status file records repository work, not an assertion that the wider ADI ecosystem is already operating.
