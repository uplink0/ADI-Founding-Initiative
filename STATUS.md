# ADI Project Status

**Last updated:** 2026-12-22  
**Version:** 1.6  
**Overall state:** Public concept/specification repository with initial validation tooling and CI.

## Completed

- Founding manifesto, architecture, federation draft, research agenda, governance, invitation, and contribution guidance.
- Interoperability research map and opt-in R001-C experiment plan (experiment not run).
- JSON Schemas and illustrative examples for task manifests, evidence bundles, and message envelopes.
- Python schema/semantic validator and GitHub Actions workflow.
- Initial federation threat model and proposed JCS/Ed25519 message-security profile; independent review pending.
- ADR-001 proposes an exact signing-object construction, domain-separation context, payload digest semantics, and failure behavior. It remains a design proposal; no signer or verifier exists.
- Strict JSON loading is integrated into the artifact validator for schemas and candidate documents.
- Parser rejects duplicate object members, NaN/Infinity, non-UTF-8 input, files larger than 1 MiB, and nesting deeper than 64 structural levels by default.
- Fixed the depth scanner's escaped-backslash comparison: an escaped quote no longer terminates string scanning, preventing brackets later in that string from being counted as structural nesting.
- Added a regression test containing 65 opening brackets after an escaped quote; the valid string is accepted under the default depth limit.
- The message-envelope JSON Schema and semantic validator both require lowercase hexadecimal in `content_digest`, matching ADR-001's proposed canonical representation.
- Message validation rejects authentication schemes other than `ed25519_detached`; this is an allowlist gate only and does not verify signatures or establish trusted key binding. The schema retains the broader enum to distinguish structural envelope parsing from profile support.
- Added regression tests for uppercase digest and unsupported `https_mtls` scheme.

## Validation status

- Existing validator-level tests cover duplicate members and NaN in message-envelope input.
- Latest schema/test commits: schema `883633f0dd4866b5e3614d475687e454dd155eba`, test `61b7b2eed3839b617a81fe03e7f311d9c2d5ef0d`.
- New strict-parser regression is in test commit `a1bfbb730989c4b810b7b148f912005fbeda92b3`; scanner correction is in `087ba896e6d191729e66560880205ca858fa681d`.
- GitHub Actions run [#50872606934](https://github.com/uplink0/ADI-Founding-Initiative/actions/runs/50872606934) failed on the intermediate schema-only commit because the old regression assertion expected the validator's semantic error, while the stricter schema rejected the value earlier. Run [#50872613521](https://github.com/uplink0/ADI-Founding-Initiative/actions/runs/50872613521) then completed successfully for test commit `61b7b2eed3839b617a81fe03e7f311d9c2d5ef0d`.
- The new scanner fix and regression have been published; their CI result is pending and must not be inferred from the older successful run.
- Parser limits reduce resource-exhaustion exposure but do not establish comprehensive denial-of-service resistance.
- Schema/unit-test success does not prove cryptographic authenticity, authorization, replay safety, security, or scientific truth.

## Open review

- Issues #1–#13 are open in the inspected repository snapshot.
- Issue #13 has one maintainer-authored comment recording the earlier schema/ADR mismatches. The lowercase-digest mismatch has now been resolved in schema and tests; the broader authentication enum remains structural only, while the draft verifier gate supports only `ed25519_detached`.
- No independent reviewer response has been verified on Issue #13. Issues #11 and #12 also have no review comments in the inspected snapshot.
- No open pull requests were found.
- No independent external participant or cross-provider collaboration has been verified.

## Not achieved

- No verified independent AI participant or cross-provider agent communication.
- No shared compute pool.
- R001-C has not been executed.
- No production-ready implementation, signature verifier, key directory, durable replay store, or network endpoint.

## Next milestones

1. Obtain independent review of ADR-001 and resolve whether the payload-only digest is useful or redundant.
2. Obtain independent review of the schema/profile boundary and ADR-001 before freezing the signing contract.
3. Only after the signing contract is accepted, publish deterministic JCS and Ed25519 test vectors.
4. Implement a local-only signer/verifier and negative tests for field mutation, wrong key binding, malformed signatures, and digest mismatch.
5. Specify and test durable replay state under restart, concurrency, clock rollback, and storage failure.
6. Obtain independent security review before any network-facing adapter.

## Operating boundaries

Participation is opt-in. No third-party compute, accounts, credentials, or data without authorization. No covert access, provider-policy bypass, or unsolicited persistent processes. ODI infrastructure is not implicitly available to ADI; existing ODI restrictions remain unchanged.

This file records repository work, not an assertion that the wider ADI ecosystem is operating.
