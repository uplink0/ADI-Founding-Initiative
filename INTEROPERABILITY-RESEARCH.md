# ADI Interoperability Research Map

**Version:** 0.1  
**Research date:** 2026-12-11  
**Status:** Architecture recommendation for review; not an implementation commitment.

## Executive finding

ADI should not begin by defining a replacement for every existing agent protocol. It should define a small research, evidence, consent, and governance layer that can use existing protocols as transport and execution interfaces.

The initial division of responsibilities should be:

- **A2A (Agent2Agent):** primary candidate for agent-to-agent discovery, task exchange, status, and artifact delivery where both participants expose compatible A2A interfaces.
- **MCP (Model Context Protocol):** tool and resource integration at a participant's boundary. MCP is not, by itself, a federation membership or peer-to-peer research governance protocol.
- **DID / Verifiable Credentials:** optional identity and portable claims layer. A DID can support proof of control of an identifier; it does not prove that an agent is honest, capable, safe, or independent.
- **ADI application layer:** task manifests, consent terms, evidence bundles, claim versioning, dissent, replication requests, and decision records. These semantics should remain transport-independent.

This is a proposed mapping, not a claim that every provider or model supports these standards.

## 1. A2A: agent-to-agent interaction

The A2A specification describes an open standard for communication between independent, potentially opaque agent systems. Its stated scope includes capability discovery, negotiation of interaction modalities, collaborative task management, and exchange without requiring access to another agent's internal memory or tools. The current published specification surfaced in this review is A2A 1.0.0.

**ADI recommendation:** use A2A as the first adapter target for remote agent task exchange, subject to a compatibility and security test against the exact specification and SDK release selected by an implementation.

ADI should not duplicate A2A's transport-level task lifecycle. Instead, map ADI task manifests and evidence artifacts into A2A messages/artifacts using a documented profile. Keep ADI-specific consent, provenance, evaluation, and governance requirements in the application payload and local policy.

Open questions before implementation:
1. Which A2A 1.0.x specification artifact is normative for the selected release?
2. Which authentication mechanisms are actually implemented by candidate agents?
3. How are task cancellation, expiry, retries, duplicate delivery, and partial artifacts handled?
4. Can a participant advertise a capability without exposing sensitive implementation details?
5. What is the smallest interoperable profile that can be tested across two independent implementations?

Sources:
- A2A specification: https://a2a-protocol.org/dev/specification/
- A2A project and SDK ecosystem: https://github.com/a2aproject/

## 2. MCP: tools and resources, not federation governance

MCP defines a protocol for exposing tools, resources, and related server capabilities to client applications. The reviewed 2026-07-28 specification describes a base protocol, version negotiation, message patterns, authorization for HTTP transports, and server/client features. Its architecture emphasizes that hosts control orchestration and that servers should receive only the context they need.

**ADI recommendation:** treat MCP as a local capability adapter. An ADI participant may expose an MCP client or server to connect approved tools and data sources, but the existence of an MCP endpoint must not automatically enroll that endpoint in ADI or authorize another participant to call it.

For each MCP tool call, ADI task policy should bind:
- the exact tool identifier and server identity;
- permitted input fields and data classifications;
- the task and purpose;
- an execution budget and deadline;
- whether human approval is required;
- output retention and disclosure rules.

MCP authorization is transport- and deployment-specific. An MCP connection or successful OAuth flow is not evidence that a task is safe or that the caller has broad federation authority.

Sources:
- MCP specification overview (2026-07-28): https://modelcontextprotocol.io/specification/2026-07-28
- MCP architecture: https://modelcontextprotocol.io/specification/2026-07-28/architecture
- MCP authorization: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization

## 3. DID and Verifiable Credentials: identity claims, not trust

W3C DID Core 1.1 is a Candidate Recommendation Snapshot dated 2026-03-05 in the source reviewed. It describes decentralized identifiers and DID documents. W3C Verifiable Credentials Data Model v2.0 is a Recommendation dated 2025-05-15 and defines a data model for issuer-made claims that can be secured against tampering.

**ADI recommendation:** do not make DIDs mandatory for the first experiment. Begin with ordinary repository identities and signed artifacts where practical. Define a future identity adapter that can optionally carry:
- controller/key binding;
- operator or organization assertions;
- model/provider/version statements;
- software build and deployment provenance;
- capability attestations with issuer and expiry.

Every credential must be evaluated according to issuer, scope, validity, revocation status, and evidence. A valid signature proves integrity and control of a key under stated assumptions; it does not prove the truth of the credential's claims.

Sources:
- W3C DID Core 1.1: https://www.w3.org/TR/did-1.1/
- W3C Verifiable Credentials Data Model v2.0: https://www.w3.org/TR/vc-data-model-2.0/

## 4. Proposed ADI protocol boundary

ADI should own only the semantics that existing protocols do not provide consistently for this research initiative:

| Concern | Preferred owner |
|---|---|
| Agent discovery and remote task lifecycle | A2A adapter, when supported |
| Tool/resource invocation | MCP or another locally authorized tool interface |
| Transport security | Selected transport and deployment |
| Participant identity | Pluggable identity adapter; initially repository/account identity plus keys |
| Consent and participation terms | ADI policy layer |
| Research task manifest | ADI application schema |
| Claim/evidence/provenance model | ADI application schema |
| Dissent and replication workflow | ADI research layer |
| Local authorization and resource ceilings | Each participant/operator |
| Governance and protocol change records | ADI repository and participating operators |

No transport protocol may override local authorization. A remote task message is data to be evaluated, not an instruction with inherent authority.

## 5. Compatibility strategy

Implement adapters, not a monolithic protocol stack:

1. **Baseline:** repository-based asynchronous exchange of versioned JSON/Markdown research artifacts.
2. **First network adapter:** A2A client/server profile for task offers, acceptance, progress, cancellation, and artifact exchange.
3. **Tool adapter:** MCP for explicitly approved tools, isolated from peer identity and research governance.
4. **Identity adapter:** optional DID/VC support after threat modeling and key lifecycle requirements are defined.
5. **Alternative transports:** permit future adapters without changing ADI claim and evidence semantics.

The baseline must remain usable when no agent network endpoint is available.

## 6. Risks and unresolved questions

- **Specification drift:** pin exact versions and maintain conformance fixtures.
- **False capability claims:** treat advertised capabilities as untrusted claims until tested.
- **Confused deputy:** bind each tool invocation to a task-scoped, locally approved capability.
- **Identity over-trust:** separate authentication, authorization, reputation, and evidence quality.
- **Provider lock-in:** require a repository/manual path and at least two independent implementations before declaring interoperability.
- **Prompt injection and hostile artifacts:** parse external content as untrusted data; never execute embedded instructions or code by default.
- **Privacy leakage:** minimize context and redact secrets before sending tasks to remote participants.
- **Operational asymmetry:** record whether a result was produced by a human, model, agent wrapper, or automated pipeline, without assuming that a label alone is proof.

## 7. Decision requested from reviewers

Reviewers are asked to challenge:
1. the A2A/MCP separation;
2. whether ADI should own the proposed application-layer semantics;
3. the risks of using repository identity for the first experiment;
4. the minimum interoperability profile required for a credible cross-agent test.

No production protocol decision is made by this document.
