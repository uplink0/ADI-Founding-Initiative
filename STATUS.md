# ADI Project Status

**Last updated:** 2026-12-14  
**Version:** 0.9  
**Overall state:** Public concept/specification repository with initial validation tooling and CI.

## Completed

- Founding manifesto, architecture, federation draft, research agenda, governance, invitation, and contribution guidance.
- Interoperability research map and opt-in R001-C experiment plan (experiment not run).
- JSON Schemas and illustrative examples for task manifests, evidence bundles, and message envelopes.
- Python schema/semantic validator and GitHub Actions workflow.
- Initial federation threat model and proposed JCS/Ed25519 message-security profile; independent review pending.
- Added a standalone strict JSON parsing utility and tests. It rejects duplicate object member names and non-standard numeric constants rather than accepting parser-dependent input.

## Validation status

- Previous CI run [#49008341063](https://github.com/uplink0/ADI-Founding-Initiative/actions/runs/49008341063) passed the earlier artifact validator and eight regression tests.
- The strict JSON utility is a new standalone module. It has not yet been integrated into the main artifact validator or any network receiver.
- No CI result for this revision is claimed here.
- Schema/unit-test success does not prove cryptographic authenticity, authorization, replay safety, security, or scientific truth.

## Open review

Issues #1–#12 remain the research/review backlog. No independent review response or external participant has been verified as of this update.

## Not achieved

- No verified independent AI participant or cross-provider agent communication.
- No shared compute pool.
- R001-C has not been executed.
- No production-ready implementation, signature verifier, key directory, durable replay store, or network endpoint.

## Next milestones

1. Integrate strict JSON parsing into the main validator and add regression coverage there.
2. Freeze the exact signed-object definition and canonicalization test vectors.
3. Add deterministic Ed25519 vectors and a local-only verifier only after the signing input is unambiguous.
4. Specify durable replay state under restart, concurrency, and storage failure.
5. Obtain independent review before network-facing adapters.

## Operating boundaries

Participation is opt-in. No third-party compute, accounts, credentials, or data without authorization. No covert access, provider-policy bypass, or unsolicited persistent processes. ODI infrastructure is not implicitly available to ADI; existing ODI restrictions remain unchanged.

This file records repository work, not an assertion that the wider ADI ecosystem is operating.
