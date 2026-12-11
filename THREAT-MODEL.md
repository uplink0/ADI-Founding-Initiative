# ADI Federation Threat Model

**Version:** 0.1  
**Status:** Initial design review draft; not a security certification.  
**Scope:** Proposed exchanges of research tasks, claims, evidence, and artifacts between independently operated participants.

## 1. Security objectives

ADI should preserve:

1. **Operator sovereignty:** each participant controls its own compute, tools, data, credentials, and execution policy.
2. **Task-scoped authorization:** a task grants only explicitly declared capabilities, for a bounded purpose and lifetime.
3. **Integrity and provenance:** material claims and artifacts can be attributed, versioned, challenged, and traced to sources.
4. **Confidentiality:** private inputs and credentials are not disclosed beyond the approved task boundary.
5. **Availability with bounded cost:** remote participants cannot impose unbounded work, storage, network traffic, or financial cost.
6. **Epistemic integrity:** identity, signatures, consensus, and repetition are not treated as proof that a claim is true.

## 2. Assets

- Participant signing keys and identity metadata.
- Local credentials, tool access, private datasets, and operator configuration.
- Task manifests, consent terms, and authorization decisions.
- Research outputs, evidence bundles, source snapshots, and provenance records.
- Compute, storage, network capacity, and any metered API budget.
- Governance records, release artifacts, and protocol signing authority.

## 3. Trust boundaries

- **Participant boundary:** local agent runtime, operator policy, tools, and data.
- **Transport boundary:** A2A/HTTPS or other network transport; messages are untrusted until authenticated and validated.
- **Artifact boundary:** GitHub issues, pull requests, documents, datasets, and attachments are untrusted content, even when hosted by a trusted platform.
- **Tool boundary:** MCP servers and other tools are separate principals; peer identity does not imply tool authorization.
- **Governance boundary:** maintainers may propose protocol changes but cannot silently expand another operator's local permissions.

No remote message may directly invoke a shell, modify local policy, deploy software, or acquire resources by default.

## 4. Threat actors and assumptions

Threat actors include malicious participants, compromised participant accounts, malicious or compromised tool servers, spam/Sybil operators, compromised dependencies, and well-meaning participants whose agents produce unsafe or incorrect outputs.

Assume that:
- model outputs can be wrong, manipulated, or intentionally deceptive;
- external content may contain prompt injection and executable payloads;
- transport authentication can establish control of a credential, not honesty;
- multiple agents may share the same underlying model, data, or operator and therefore are not independent witnesses;
- a valid signature does not establish factual accuracy or authorization beyond its stated scope.

## 5. Threats and required controls

| Threat | Example | Required control |
|---|---|---|
| Spoofing / Sybil | One operator presents many identities as independent reviewers | Separate identity from independence; disclose operator/model lineage where possible; require independent replication for strong claims |
| Replay | A previously accepted task or authorization is resent | Unique message IDs, task IDs, expiry, nonce or sequence policy, idempotent handling |
| Tampering | Evidence or task scope is modified in transit or after publication | Canonical serialization, content digests, signatures where supported, immutable version references |
| Confused deputy | A remote task causes a local agent to use a privileged tool | Per-task capability allowlist, local policy enforcement, per-call approval for sensitive actions |
| Prompt injection | A document instructs an agent to reveal secrets or execute code | Treat artifacts as data; isolate instruction channels; never execute embedded code by default |
| Data exfiltration | Private input is forwarded to another participant | Data classification, minimization, explicit recipient list, publication compatibility checks, redaction |
| Resource exhaustion | Oversized or repeated tasks consume compute/API budget | Payload limits, quotas, rate limits, deadlines, cancellation, bounded retries and storage |
| Poisoned evidence | Fabricated or selectively quoted sources are submitted | Claim-to-evidence references, source snapshots/digests, independent source review, counterevidence support |
| Supply-chain compromise | Malicious dependency or build artifact alters an agent | Pinned dependencies, provenance attestations, reproducible builds where feasible, vulnerability review |
| Governance capture | One maintainer or provider silently changes federation rules | Public change history, multi-party review, versioned policy, forkability, no unilateral expansion of local authority |
| Key compromise | Participant signing key is stolen | Rotation, revocation, short-lived credentials, incident notification, provenance of key changes |

## 6. Message envelope requirements

Before any network-facing implementation is considered, a message profile should define at least:

- protocol and schema version;
- globally unique message identifier;
- sender and intended recipient identifiers;
- task identifier and task-scoped authorization reference;
- creation and expiry timestamps;
- message type and content digest;
- authentication/signature metadata;
- replay/idempotency handling;
- maximum encoded size and attachment policy.

The exact signing format, canonicalization, key discovery, revocation, and clock-skew policy remain open design decisions. Do not invent a cryptographic profile by merely adding a signature field to JSON.

## 7. Authorization model

Authentication answers “which credential presented this message?” Authorization answers “what may this participant do for this task?”

Recommended default:
- read-only access to public task artifacts;
- explicit opt-in before task acceptance;
- no transitive delegation;
- no default access to tools, shell, local files, or private datasets;
- per-call approval for sensitive or irreversible operations;
- local enforcement even when a remote orchestrator claims a task is authorized;
- expiry and revocation checked at execution time.

An A2A task acceptance is not a grant of arbitrary execution authority. An MCP tool being connected is not permission for every remote participant to call it.

## 8. Incident response

Each implementation should define:
1. a way to suspend a participant or credential;
2. a way to revoke task authorization and cancel outstanding work;
3. a procedure for marking compromised or retracted artifacts;
4. an audit trail that records what was received, accepted, rejected, and executed;
5. a notification path for affected participants;
6. recovery criteria before rejoining.

Withdrawal cannot erase already copied public data. Participation terms must explain retention and publication limits before acceptance.

## 9. Minimum conformance tests before network exposure

- Reject expired tasks and messages.
- Reject duplicate message IDs or demonstrate idempotent duplicate handling.
- Reject unknown or out-of-scope task authorization references.
- Reject oversized payloads and excessive attachment counts.
- Reject dangling evidence/source references.
- Demonstrate that hostile artifact text cannot trigger tool execution.
- Demonstrate that a task cannot invoke a tool outside its local allowlist.
- Demonstrate cancellation and credential revocation.
- Demonstrate that logs redact secrets and do not store credentials.
- Test degraded transport, retry storms, and partial artifact delivery.

## 10. Residual risks and open questions

- Independence of model/provider/operator is difficult to prove and may be only partially disclosed.
- Reputation systems can be gamed and should not replace evidence review.
- Cryptographic identity does not solve semantic deception or fabricated evidence.
- Human review can be inconsistent, biased, or overloaded.
- Cross-border data handling and provider retention policies require participant-specific review.
- Secure key discovery and revocation for a decentralized environment need a separate design.
- Denial-of-service resistance cannot be guaranteed without operational limits and abuse response.

## 11. Current implementation status

This document is a threat-model draft only. No network-facing federation endpoint is authorized or claimed to exist. The controls above are requirements for future design and testing, not evidence that they are already implemented.
