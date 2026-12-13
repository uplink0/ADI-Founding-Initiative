# ADI Message Security Profile — Proposal 0.1

**Status:** Design proposal for review; not an implementation or interoperability guarantee.

This document narrows the open questions in the federation envelope. It deliberately does not enable a network endpoint.

## Proposed cryptographic profile

- Canonicalization candidate: JSON Canonicalization Scheme (JCS), RFC 8785.
- Signature candidate: Ed25519, RFC 8032.
- Signature input must be domain-separated and versioned, for example the UTF-8 bytes of `ADI-FEDERATION-MESSAGE\0v0.1\0` followed by the JCS bytes of the envelope with the detached proof value omitted.
- The canonicalization and exclusion rules must be frozen in test vectors before implementations claim conformance.
- `content_digest` must have one precise subject. It must not be assumed to authenticate the entire envelope unless the exact byte/object scope and circularity handling are specified.

References: [RFC 8785 — JSON Canonicalization Scheme](https://www.rfc-editor.org/rfc/rfc8785), [RFC 8032 — EdDSA](https://www.rfc-editor.org/rfc/rfc8032).

## Verification order

A receiver should fail closed and perform checks in this order:

1. Enforce transport byte, connection, and request-rate limits before parsing.
2. Parse strict UTF-8 JSON; reject duplicate object member names and non-standard numeric constants.
3. Validate against the exact supported schema version, with format assertions enabled.
4. Check `issued_at` and `expires_at`; reject future-issued messages beyond a small configured clock-skew allowance and reject expired messages.
5. Resolve the sender key from a locally trusted key directory or an explicitly configured trust mechanism. Never trust a key merely because it is embedded in the message.
6. Verify the detached signature over the precisely specified canonical bytes.
7. Check key status and validity at the relevant time, including revocation policy.
8. Atomically reserve the replay tuple `(sender, key_id, message_id)` until at least `expires_at + clock_skew_allowance`. A duplicate must be rejected or handled idempotently under a separately specified application rule.
9. Authorize each requested operation against local policy and the independently established task consent.
10. Only then dispatch the message to a bounded application handler. Message content is data, never executable instruction.

## Replay and availability requirements

- Replay reservation must be atomic across concurrent workers.
- Cache capacity must be bounded. If capacity is exhausted, reject new messages rather than silently evicting unexpired replay records.
- A restart must not erase replay protection while previously accepted messages remain valid. A persistent store or a deliberately short acceptance window with a documented restart policy is required.
- The receiver must define behavior for clock rollback, cache unavailability, key-directory unavailability, and revocation-service unavailability. Security-sensitive modes should fail closed.
- Idempotency is not equivalent to replay acceptance: duplicate delivery may return a previously stored result only when the operation is explicitly idempotent and the result is bound to the same authenticated sender, message ID, and request digest.

## Key lifecycle

- Key identifiers are opaque references, not proof of identity.
- Key enrollment, proof of possession, rotation overlap, revocation propagation, compromise recovery, and historical verification must be specified by the deployment's trust model.
- A self-asserted public key proves control of that key only after successful signature verification; it does not establish a real-world identity, organizational affiliation, or trustworthiness.
- Key rotation must not silently authorize an old key indefinitely. Revocation freshness and offline behavior must be explicit.

## Required conformance vectors before implementation

1. Valid canonical envelope/signature pair.
2. One-byte payload mutation.
3. Changed recipient, scope, expiry, or message type.
4. Duplicate JSON member names.
5. Same message ID from same sender/key.
6. Same message ID from a different sender or key.
7. Expired and future-issued messages at clock-skew boundaries.
8. Revoked key and unavailable key-status source.
9. Concurrent duplicate deliveries.
10. Replay-store restart and capacity exhaustion.

## Non-goals and limitations

This proposal does not implement JCS, Ed25519, key discovery, a replay cache, transport limits, authorization, or durable delivery. It does not choose a global identity provider or trust authority. The message schema remains a structural contract only. Independent review and executable test vectors are required before any network-facing adapter is built.

## Open decisions

- Whether JCS is suitable for the payload types ADI permits, especially numeric values and Unicode edge cases.
- Whether signature input should cover the full envelope minus authentication proof, or a separately versioned signing object.
- How sender keys are enrolled and how revocation freshness is established without a central authority.
- Whether replay state is local to one participant or shared across that participant's replicas.
