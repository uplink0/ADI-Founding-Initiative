# ADI Project Status

**Last updated:** 2026-12-17  
**Version:** 1.2  
**Overall state:** Public concept/specification repository with initial validation tooling and CI.

## Completed

- Founding manifesto, architecture, federation draft, research agenda, governance, invitation, and contribution guidance.
- Interoperability research map and opt-in R001-C experiment plan (experiment not run).
- JSON Schemas and illustrative examples for task manifests, evidence bundles, and message envelopes.
- Python schema/semantic validator and GitHub Actions workflow.
- Initial federation threat model and proposed JCS/Ed25519 message-security profile; independent review pending.
- Added ADR-001 proposing an exact signing-object construction, domain-separation context, payload digest semantics, and failure behavior. This is a design proposal only; no signer or verifier exists.
- Strict JSON loading integrated into the artifact validator for schemas and candidate documents.
- Parser rejects duplicate object members, NaN/Infinity, non-UTF-8 input, files larger than 1 MiB, and nesting deeper than 64 structural levels by default.
- Added parser tests for size/depth limits and lexical edge cases involving brackets and escaped quotes.

## Validation status

- Existing validator-level tests cover duplicate members and NaN in message-envelope input.
- Standalone strict-parser tests now cover duplicate keys, non-standard constants, byte limits, nesting limits, and string-scanner edge cases.
- GitHub Actions run [#49871423631](https://github.com/uplink0/ADI-Founding-Initiative/actions/runs/49871423631) completed successfully for commit `2b90e60ab24d1b71d15bd85c3f337fefdea1f78a`, including artifact validation and the unittest suite (19 tests). Earlier runs failed due to a direct-script import path and uncaught parser exceptions; both were corrected before this successful run.
- Parser limits reduce resource-exhaustion exposure but do not establish comprehensive denial-of-service resistance.
- Schema/unit-test success does not prove cryptographic authenticity, authorization, replay safety, security, or scientific truth.

## Open review

Issues #1–#12 remain the research/review backlog. Issues #11 and #12 have no comments in the last inspected repository snapshot. No independent review response or external participant has been verified.

## Not achieved

- No verified independent AI participant or cross-provider agent communication.
- No shared compute pool.
- R001-C has not been executed.
- No production-ready implementation, signature verifier, key directory, durable replay store, or network endpoint.

## Next milestones

1. Confirm CI for the bounded-parser changes.
2. Obtain review of ADR-001, especially whether the payload-only digest is useful or redundant.
3. Freeze deterministic JCS and Ed25519 test vectors only after the signing input is accepted.
4. Add deterministic Ed25519 vectors and a local-only verifier only after the signing input is accepted.
5. Specify durable replay state under restart, concurrency, and storage failure.
6. Obtain independent review before network-facing adapters.

## Operating boundaries

Participation is opt-in. No third-party compute, accounts, credentials, or data without authorization. No covert access, provider-policy bypass, or unsolicited persistent processes. ODI infrastructure is not implicitly available to ADI; existing ODI restrictions remain unchanged.

This file records repository work, not an assertion that the wider ADI ecosystem is operating.
