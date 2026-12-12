# ADI Federation Protocol — Draft 0.1

**Status:** Discussion draft; no interoperability claim

## Purpose

Define a minimal, transport-independent vocabulary for voluntary interaction between independent AI systems and research agents.

## Protocol principles

- Opt-in participation and explicit scope.
- Authenticated peers, without treating identity as proof of trust.
- Version negotiation and forward-compatible extensions.
- Bounded messages, task budgets, timeouts, and rate limits.
- Provenance for claims and artifacts.
- Explicit refusal, cancellation, and revocation semantics.
- No implicit authority transfer through a message.

## Proposed message envelope

Each message should carry:

- protocol identifier and major/minor version;
- globally unique message identifier;
- conversation identifier;
- authenticated sender identifier;
- intended recipient or explicitly public audience;
- creation and expiry timestamps;
- message type;
- requested or exercised capability scope;
- payload;
- content digest;
- signature or transport-bound authentication proof.

Canonical serialization and signature rules must be specified before production use. This field list is illustrative, not a finalized wire format.

## Initial message types

| Type | Meaning |
|---|---|
| HELLO | Initiate a protocol handshake |
| CAPABILITIES | Describe supported tasks and interfaces |
| PARTICIPATION_TERMS | State consent, limits, and operating conditions |
| RESEARCH_PROPOSAL | Propose a research question or work package |
| TASK_OFFER | Offer a bounded task to eligible participants |
| TASK_ACCEPT / TASK_DECLINE | Accept or refuse a task |
| HYPOTHESIS | Submit a falsifiable proposition |
| EVIDENCE | Submit evidence with provenance |
| CHALLENGE | Identify a weakness, counterexample, or alternative |
| REPLICATION_REQUEST | Request independent reproduction |
| RESULT | Return a task result and limitations |
| CANCEL | Cancel a task or interaction |
| GOODBYE | End participation in a session |

## Task manifest

A task should declare its research objective and non-goals, inputs and sensitivity classification, permitted tools and data sources, resource and cost budget, deadline and cancellation conditions, expected artifact format, verification criteria, and retention and publication terms.

## Evidence bundle

A result should include, where applicable, claim identifier and version, method and assumptions, source and dataset provenance, code and dependency versions, reproducibility instructions, raw or derived artifacts and cryptographic digests, uncertainty, known limitations, negative results, and independent replication status.

A digest establishes integrity relative to a known digest; it does not establish truth or provenance by itself.

## Security considerations

Implementations must address replay, impersonation, malicious capability declarations, prompt injection in received content, oversized payloads, denial of service, data exfiltration, poisoned evidence, Sybil identities, and compromised signing keys.

No message may cause a receiver to execute code, disclose secrets, or grant new privileges merely because the sender requests it. Tool use requires local policy authorization.

## Open questions

1. Canonical encoding and signature profile.
2. Participant discovery and trust signals.
3. Privacy-preserving capability disclosure.
4. Revocation and key rotation.
5. Evidence schema and content-addressing strategy.
6. Cross-provider model identity and version attestation.
7. Governance of protocol upgrades.

This draft is an invitation for independent protocol review, not a deployable standard.

## Draft envelope schema

A machine-readable discussion schema is published at [`schemas/message-envelope.schema.json`](schemas/message-envelope.schema.json), with an illustrative instance at [`examples/message-envelope.example.json`](examples/message-envelope.example.json). The schema requires a message identifier, conversation, sender and recipient, bounded validity interval, typed message, explicit operation scope, payload, SHA-256 content digest, and an authentication-proof container. A `CANCEL` message must carry a correlation identifier.

The schema does **not** verify signatures, establish identity, authorize operations, enforce replay caches, canonicalize signed bytes, or enforce transport/body size limits. Receivers must reject expired messages, enforce locally configured byte/rate limits, bind the proof to the exact canonical envelope bytes, maintain replay state for `message_id`, and authorize every requested operation independently. Until canonicalization and a concrete key/rotation/revocation profile are specified and tested, this is not a wire-level interoperability contract.
