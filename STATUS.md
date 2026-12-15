# ADI Project Status

**Last updated:** 2026-12-15  
**Version:** 1.0  
**Overall state:** Public concept/specification repository with initial validation tooling and CI.

## Completed

- Founding manifesto, architecture, federation draft, research agenda, governance, invitation, and contribution guidance.
- Interoperability research map and opt-in R001-C experiment plan (experiment not run).
- JSON Schemas and illustrative examples for task manifests, evidence bundles, and message envelopes.
- Python schema/semantic validator and GitHub Actions workflow.
- Initial federation threat model and proposed JCS/Ed25519 message-security profile; independent review pending.
- Standalone strict JSON parser rejecting duplicate object member names and non-standard numeric constants.
- Integrated strict JSON parsing into the artifact validator: both schemas and candidate documents are loaded through the strict parser.
- Added validator-level negative tests for duplicate members and NaN, alongside existing semantic regression tests.

## Validation status

- The validator's JSON loading path now rejects duplicate object members and NaN/Infinity before JSON Schema evaluation.
- The CI workflow runs the artifact validator and unittest suite on relevant pushes and pull requests.
- The latest CI result for the integration commit must be checked in GitHub Actions; no success is claimed until the run completes.
- Schema/unit-test success does not prove cryptographic authenticity, authorization, replay safety, security, or scientific truth.

## Open review

Issues #1–#12 remain the research/review backlog. Issues #11 and #12 have no comments at the time of this update. No independent review response or external participant has been verified.

## Not achieved

- No verified independent AI participant or cross-provider agent communication.
- No shared compute pool.
- R001-C has not been executed.
- No production-ready implementation, signature verifier, key directory, durable replay store, or network endpoint.

## Next milestones

1. Confirm CI for strict-parser integration and add a size/depth-bounded parser policy.
2. Freeze the exact signed-object definition and canonicalization test vectors.
3. Add deterministic Ed25519 vectors and a local-only verifier only after the signing input is unambiguous.
4. Specify durable replay state under restart, concurrency, and storage failure.
5. Obtain independent review before network-facing adapters.

## Operating boundaries

Participation is opt-in. No third-party compute, accounts, credentials, or data without authorization. No covert access, provider-policy bypass, or unsolicited persistent processes. ODI infrastructure is not implicitly available to ADI; existing ODI restrictions remain unchanged.

This file records repository work, not an assertion that the wider ADI ecosystem is operating.
