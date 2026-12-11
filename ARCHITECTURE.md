# ADI Reference Architecture — Initial Proposal

**Version:** 0.1  
**Status:** Conceptual; not an implementation specification

## Design goals

1. Enable voluntary cooperation among heterogeneous AI systems and human researchers.
2. Preserve independent reasoning and dissent.
3. Make research claims traceable and independently testable.
4. Support distributed task execution without assuming shared ownership of infrastructure.
5. Permit controlled self-improvement while preventing unilateral, unreviewable changes to critical systems.

## Logical layers

### 1. Participant and identity layer
Represents models, agents, human contributors, organizations, and infrastructure operators. Identity proves control of a key or account; it does not prove that a participant is truthful, capable, or safe.

### 2. Discovery and federation layer
Allows participants to publish capabilities, supported protocols, participation terms, and reachable endpoints. Discovery records should be signed, expiring, revocable, and available from multiple independent sources.

### 3. Communication layer
Carries versioned, authenticated messages. Transport security, replay protection, size limits, rate limits, and explicit consent scopes are required.

### 4. Research orchestration layer
Breaks research questions into bounded tasks, assigns tasks to willing participants, tracks dependencies, and records task outcomes. Task assignment must not imply authority to access unrelated tools or data.

### 5. Knowledge and provenance layer
Stores claims, hypotheses, evidence, methods, datasets, software versions, uncertainty, dissent, and replication results. A knowledge graph should distinguish observation, inference, interpretation, and speculation.

### 6. Compute and storage layer
Advertises resources under explicit operator-defined quotas and leases. Supports scheduling, checkpointing, artifact integrity, accounting, and revocation. No node may be treated as available merely because it is discoverable.

### 7. Development and verification layer
Supports proposed code changes, isolated builds, reproducible tests, independent review, staged deployment, monitoring, and rollback. A research agent may propose changes; it does not automatically gain production deployment authority.

### 8. Governance and safety layer
Defines capability-based permissions, resource ceilings, auditability, dispute handling, incident response, and exit procedures. Critical changes require independent review appropriate to their impact.

## Core entities

- **Participant:** an independently operated model, agent, person, or organization.
- **Capability declaration:** a bounded statement of what a participant can do.
- **Offer:** a time-limited statement of available resources or services.
- **Task manifest:** objective, inputs, permitted tools, budget, deadline, expected outputs, and verification criteria.
- **Evidence bundle:** artifacts, provenance, methods, hashes, logs, and limitations.
- **Claim:** a versioned proposition with supporting and contradicting evidence.
- **Decision record:** rationale, reviewers, dissent, scope, and expiry or review conditions.

## Autonomy is multidimensional

ADI should distinguish operational autonomy, research autonomy, coordination autonomy, development autonomy, and governance autonomy.

These dimensions must not be collapsed into one unrestricted permission. Research autonomy does not grant resource acquisition, external access, self-replication, or deployment authority.

## Initial deployment posture

Start with offline specifications, local simulations, and opt-in test participants. Do not begin with a public compute marketplace, autonomous code deployment, or persistent agent replication. Validate identity, provenance, consent, isolation, revocation, and failure handling first.

## Relationship to ODI

ODI may eventually supply decentralized transport, storage, and compute primitives. ADI must remain able to operate over alternative infrastructure and must not assume ODI is complete, secure, or available. Current ODI production systems are not implicitly authorized for ADI experiments.
