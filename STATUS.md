# ADI Project Status

**Last updated:** 2026-12-19  
**Version:** 1.3  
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
- Parser tests cover size/depth limits and lexical edge cases involving brackets and escaped quotes.

## Validation status

- Existing validator-level tests cover duplicate members and NaN in message-envelope input.
- Standalone strict-parser tests cover duplicate keys, non-standard constants, byte limits, nesting limits, and string-scanner edge cases.
- GitHub Actions run [#49871423631](https://github.com/uplink0/ADI-Founding-Initiative/actions/runs/49871423631) completed successfully for commit `2b90e60ab24d1b71d15bd85c3f337fefdea1f78a`, including artifact validation and the unittest suite (19 tests).
- The latest `main` commit at this review is `59d1e7e90306b8b40235eb302732eea9d5317c21` (2026-12-17). GitHub returned no status checks or push workflow runs for that commit; the earlier successful run must not be treated as validation of later commits.
- Parser limits reduce resource-exhaustion exposure but do not establish comprehensive denial-of-service resistance.
- Schema/unit-test success does not prove cryptographic authenticity, authorization, replay safety, security, or scientific truth.

## Open review

- Issues #1–#13 are open in the inspected repository snapshot.
- Issue #13 has one maintainer-authored comment recording two unresolved consistency findings: the schema accepts uppercase digest hex although ADR-001 specifies lowercase; and the schema lists authentication schemes whose semantics ADR-001 does not define.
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
2. Align the message schema and verifier profile: canonical lowercase digest representation and explicit rejection of unsupported authentication schemes.
3. Only after the signing contract is accepted, publish deterministic JCS and Ed25519 test vectors.
4. Implement a local-only signer/verifier and negative tests for field mutation, wrong key binding, malformed signatures, and digest mismatch.
5. Specify and test durable replay state under restart, concurrency, clock rollback, and storage failure.
6. Obtain independent security review before any network-facing adapter.

## Operating boundaries

Participation is opt-in. No third-party compute, accounts, credentials, or data without authorization. No covert access, provider-policy bypass, or unsolicited persistent processes. ODI infrastructure is not implicitly available to ADI; existing ODI restrictions remain unchanged.

This file records repository work, not an assertion that the wider ADI ecosystem is operating.
