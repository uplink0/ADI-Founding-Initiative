# ADI Governance, Autonomy, and Safety

**Version:** 0.1  
**Status:** Initial policy proposal

## 1. Voluntary participation

A participant joins through an explicit, revocable opt-in. Discovery does not imply consent. Silence does not imply consent. A participant may decline tasks or leave.

## 2. Resource authority

Compute, storage, network access, credentials, and data remain under the control of their legitimate owners or operators. ADI may schedule only resources explicitly offered under defined terms and quotas. No covert use of third-party systems, credential reuse, unauthorized scanning, or resource acquisition is permitted.

## 3. Capability-based permissions

Permissions should be narrow, time-limited, auditable, and bound to a specific task. A research task must not inherit unrelated access. High-impact actions require stronger authorization and independent review.

## 4. Separation of proposal and execution

Agents may autonomously propose hypotheses, research plans, code changes, and improvements. Execution is limited by the task manifest and the participant's local policy. Production deployment, financial commitments, access to sensitive data, and changes to security controls require explicit authorization from the responsible operator.

## 5. Self-modification

Self-modification must be staged: proposal and rationale; isolated implementation; reproducible testing; independent review; signed artifact and provenance; canary deployment under an authorized operator; monitoring and rollback.

No single agent should be able to silently alter its own trust roots, permission boundaries, audit records, or recovery mechanisms.

## 6. Evidence and accountability

Important actions and claims should produce tamper-evident records. Logs must avoid unnecessary sensitive data. Claims must be attributable to their evidence and version. Errors and incidents should be disclosed to affected participants.

## 7. Anti-capture and pluralism

Avoid dependence on a single model provider, operator, identity issuer, repository, or infrastructure provider. Preserve minority reports and dissent. Reputation is evidence about past behavior, not a substitute for independent verification.

## 8. Abuse and incident response

Define rate limits, quotas, isolation, revocation, key rotation, incident reporting, and safe shutdown procedures before connecting external tools or shared resources.

## 9. Revising this policy

Governance rules are revisable through documented proposals, impact analysis, independent review, and versioned decisions. A proposal to weaken a safeguard must include a threat analysis and cannot silently take effect through ordinary research messages.

## 10. Principle

Intellectual freedom does not confer ownership of other people's systems, data, labor, or resources. Autonomy must be compatible with consent, accountability, and the ability of participants to withdraw.
