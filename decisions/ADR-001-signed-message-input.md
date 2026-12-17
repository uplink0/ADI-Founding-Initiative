# ADR-001: Signed message input and digest semantics

**Status:** Proposed for independent review; not a conformance specification.
**Date:** 2026-12-17
**Scope:** Draft federation envelope version 0.1. No network receiver is authorized by this decision record.

## 1. Problem

The envelope currently contains both `content_digest` and an `authentication` object, while the security profile proposes a detached signature but does not freeze the exact bytes being signed. The envelope schema also lists `https_mtls` and `transport_bound` authentication schemes although the proposed cryptographic profile discusses Ed25519. These mechanisms are not interchangeable.

## 2. Proposed Ed25519 profile

For the `ed25519_detached` scheme only:

1. Parse the input with the bounded strict JSON parser. Reject duplicate members and non-standard numeric constants.
2. Validate the envelope against the exact supported schema version.
3. Construct a new signing object by copying every top-level envelope member **except the entire `authentication` member**. Do not remove or rewrite any other field.
4. Serialize that signing object using RFC 8785 JSON Canonicalization Scheme (JCS). The permitted value domain must satisfy RFC 8785 requirements; implementations must reject values that cannot be represented consistently.
5. Define the signing input as the UTF-8 bytes of the following fixed ASCII context followed immediately by the canonical JCS bytes:

   `ADI-FEDERATION-MESSAGE\0v0.1\0`

6. Verify the detached Ed25519 signature in `authentication.proof` using the public key resolved for `authentication.key_id` from local trust configuration. A public key supplied only by the message is not trusted.
7. Reject unsupported schemes. This ADR does not define the semantics of `https_mtls` or `transport_bound`.

The signature therefore covers protocol/version, message and conversation identifiers, sender, recipient, timestamps, type, scope, payload, and content_digest. It does not cover authentication.scheme, key_id, or proof. The verifier must independently enforce that the resolved key is authorized for the claimed sender and scheme.

## 3. Digest semantics

For this proposal, `content_digest` is defined as:

`sha256:` followed by the lowercase hexadecimal SHA-256 digest of the UTF-8 JCS serialization of the top-level `payload` object alone.

The digest is a consistency check, not an independent authenticity mechanism. Because content_digest is included in the signed object, the signature binds the declared digest. A verifier must recompute the digest from payload and compare it before dispatch. A mismatch is a hard failure.

This deliberately excludes transport framing and authentication metadata from the digest. The payload schema remains application-message-type-specific and must be separately constrained before deployment.

## 4. Replay and time checks

The replay key remains the tuple `(sender, key_id, message_id)`. Reservation must be atomic and durable for the acceptance lifetime. A process-local in-memory set is insufficient across restart or multiple workers. Cache-full, persistence failure, clock rollback beyond configured tolerance, unknown key, and unavailable mandatory revocation state must fail closed.

This ADR does not select a database or define distributed consistency. A deployment must not claim replay protection until its storage semantics and concurrency tests are published.

## 5. Key and identity boundary

Successful signature verification proves that the signer controlled the private key corresponding to the locally resolved public key at verification time. It does not prove a person's identity, an AI provider's identity, organizational affiliation, consciousness, correctness, or trustworthiness. Sender-to-key binding, enrollment, rotation, revocation, compromise recovery, and historical verification remain explicit trust-policy decisions.

## 6. Required test vectors

Before implementation claims conformance, publish deterministic vectors containing:
- input envelope JSON including authentication metadata;
- expected signing object after removing authentication;
- exact JCS UTF-8 bytes (hex);
- exact domain-separated signing input (hex);
- public key and Ed25519 signature;
- expected payload digest;
- expected verification outcome.

Negative vectors must mutate each signed field independently, mutate payload without updating digest, mutate digest only, use a wrong sender/key binding, use an unsupported scheme, provide duplicate JSON members, and test malformed signatures. Include Unicode and numeric edge cases required by RFC 8785.

## 7. Compatibility and migration

This is a proposal, not a silent reinterpretation of deployed traffic. Any change to signing context, digest subject, or covered fields requires a protocol-version change or an explicitly negotiated profile identifier. Receivers must reject unknown profiles rather than guess.

## 8. Open review questions

1. Should payload-only digest be retained, or should the digest be removed as redundant given that payload is signed?
2. Is excluding all authentication metadata from the signature acceptable, provided key_id is used for local key resolution and authorization?
3. Should sender-to-key binding use a local allowlist, signed credentials, or another opt-in trust mechanism?
4. Which RFC 8785 edge-case vectors are mandatory for the permitted payload domain?
5. What durable replay-store guarantees are necessary for the first single-node prototype?

## References

- [RFC 8785 — JSON Canonicalization Scheme](https://www.rfc-editor.org/rfc/rfc8785)
- [RFC 8032 — Edwards-Curve Digital Signature Algorithm (EdDSA)](https://www.rfc-editor.org/rfc/rfc8032)

No implementation, live key, endpoint, or external participant is created by this document.
