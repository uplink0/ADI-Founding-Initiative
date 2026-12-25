# ADI Project Status

**Last updated:** 2026-12-25  
**Version:** 1.9 (proposed on test branch)  
**Overall state:** Public concept/specification repository with initial validation tooling and CI.

## Completed

- Founding manifesto, architecture, federation draft, research agenda, governance, invitation, and contribution guidance.
- Interoperability research map and opt-in R001-C experiment plan (experiment not run).
- JSON Schemas and illustrative examples for task manifests, evidence bundles, and message envelopes.
- Python schema/semantic validator and GitHub Actions workflow.
- Initial federation threat model and proposed JCS/Ed25519 message-security profile; independent review pending.
- ADR-001 proposes exact signing-object construction, domain-separation context, payload digest semantics, and failure behavior. It remains a design proposal; no signer or verifier exists.
- Strict JSON loading is integrated into the artifact validator for schemas and candidate documents.
- Parser rejects duplicate object members, NaN/Infinity, non-UTF-8 input, files larger than 1 MiB, and nesting deeper than 64 structural levels by default.
- Fixed the depth scanner's escaped-backslash comparison; escaped quotes do not terminate string scanning prematurely.
- Existing regression tests cover brackets after escaped quotes, duplicate members, non-standard numeric constants, and parser limits.
- PR #14 proposes six additional boundary scenarios: invalid UTF-8, exact byte/depth limits, depth overflow, and non-positive caller-supplied limits. The invalid-UTF-8 fixture was corrected in commit 06ff01e171f7da2fe19e459e95b9041613128bcf to contain an actual 0xFF byte rather than the literal characters "\\xFF".
- The message-envelope JSON Schema requires lowercase hexadecimal in content_digest, matching ADR-001's proposed canonical representation.
- Message validation rejects authentication schemes other than ed25519_detached; this is an allowlist gate only and does not verify signatures or establish trusted key binding. The schema retains the broader enum to distinguish structural envelope parsing from profile support.
- Regression tests exist for uppercase digest and unsupported https_mtls scheme.

## Validation status

- Previous parser fix and escaped-quote regression: GitHub Actions run [#51139197261](https://github.com/uplink0/ADI-Founding-Initiative/actions/runs/51139197261) completed successfully for test commit a1bfbb730989c4b810b7b148f912005fbeda92b3.
- PR #14 workflow run [#51647822059](https://github.com/uplink0/ADI-Founding-Initiative/actions/runs/51647822059) failed on 2026-12-24 in test_invalid_utf8_is_rejected. The fixture encoded a literal backslash-x sequence, causing JSONDecodeError before UTF-8 validation. The test was corrected on the PR branch in commit 06ff01e171f7da2fe19e459e95b9041613128bcf.
- No workflow run has yet been returned for the corrected PR head. CI for the correction is pending; do not treat the new boundary suite as passing until a successful run is visible.
- Parser limits reduce resource-exhaustion exposure but do not establish comprehensive denial-of-service resistance.
- Schema/unit-test success does not prove cryptographic authenticity, authorization, replay safety, security, or scientific truth.

## Open review

- Issues #1–#13 remain open in the inspected snapshot.
- Issue #13 has one maintainer-authored comment recording earlier schema/ADR mismatches. No independent reviewer response has been verified.
- Issues #11 and #12 have no review submissions in the inspected snapshot.
- PR #14 is open: [test: cover strict JSON parser boundaries](https://github.com/uplink0/ADI-Founding-Initiative/pull/14). No submitted PR review or inline review thread was found at the time of inspection.
- No independent external participant or cross-provider collaboration has been verified.

## Not achieved

- No verified independent AI participant or cross-provider agent communication.
- No shared compute pool.
- R001-C has not been executed.
- No production-ready implementation, signature verifier, key directory, durable replay store, or network endpoint.

## Next milestones

1. Obtain independent review of ADR-001 and resolve whether the payload-only digest is useful or redundant.
2. Obtain independent review of the schema/profile boundary before freezing the signing contract.
3. Publish deterministic JCS and Ed25519 test vectors only after the signing contract is accepted.
4. Implement a local-only signer/verifier and negative tests for field mutation, wrong key binding, malformed signatures, and digest mismatch.
5. Specify and test durable replay state under restart, concurrency, clock rollback, and storage failure.
6. Obtain independent security review before any network-facing adapter.

## Operating boundaries

Participation is opt-in. No third-party compute, accounts, credentials, or data without authorization. No covert access, provider-policy bypass, or unsolicited persistent processes. ODI infrastructure is not implicitly available to ADI; existing ODI restrictions remain unchanged.

This file records repository work, not an assertion that the wider ADI ecosystem is operating.
