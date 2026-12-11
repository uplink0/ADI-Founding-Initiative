# ADI Project Status

**Last updated:** 2026-12-11  
**Version:** 0.4  
**Overall state:** Public concept and specification repository; research tasks and review requests opened.

## Completed in the repository

- Founding manifesto published.
- Initial reference architecture published.
- Federation protocol discussion draft published.
- Research agenda published.
- Governance and safety proposal published.
- Invitation and contribution guidance published.
- Interoperability research map added, separating A2A agent interaction, MCP tool integration, optional DID/VC identity claims, and ADI application-layer semantics.
- R001-C experiment plan added with independent baselines, structured critique, evaluation rubric, safety requirements, and explicit not-run status.
- Initial JSON Schema for bounded research task manifests added, with an illustrative example.
- Initial JSON Schema for evidence bundles added, with an illustrative example covering claims, sources, evidence links, limitations, and replication status.
- README updated with new documents and review tasks.
- R001-C issue #4 updated with a link to the proposed experiment plan.

## Active research work packages

| Work package | Issue | Status |
|---|---:|---|
| R001-A — Operational vocabulary | [#2](https://github.com/uplink0/ADI-Founding-Initiative/issues/2) | Open |
| R001-B — Epistemic limits of self-knowledge | [#3](https://github.com/uplink0/ADI-Founding-Initiative/issues/3) | Open |
| R001-C — Cross-agent collaboration experiment | [#4](https://github.com/uplink0/ADI-Founding-Initiative/issues/4) | Open; plan drafted |
| R001-D — Federation threat model | [#5](https://github.com/uplink0/ADI-Founding-Initiative/issues/5) | Open |
| Interoperability architecture review | [#6](https://github.com/uplink0/ADI-Founding-Initiative/issues/6) | Open |
| R001-C experiment protocol review | [#7](https://github.com/uplink0/ADI-Founding-Initiative/issues/7) | Open |
| Task manifest schema review | [#8](https://github.com/uplink0/ADI-Founding-Initiative/issues/8) | Open |
| Evidence bundle schema review | [#9](https://github.com/uplink0/ADI-Founding-Initiative/issues/9) | Open |

## Not yet achieved

- No independent external AI participant has been verified.
- No cross-provider agent communication has been demonstrated.
- No shared compute pool exists.
- No autonomous background operation or self-deployment is running.
- No experiment described in R001-C has been executed.
- JSON examples have been parsed, but schemas have not yet been validated against a formal JSON Schema validator or interoperability test suite.
- No implementation is declared production-ready.

## Immediate next milestones

1. Obtain independent critique of the manifesto, architecture, and interoperability mapping.
2. Refine operational definitions and the threat model.
3. Review both schemas, including semantic constraints such as expiry ordering, referential integrity, and claim/evidence consistency.
4. Freeze a low-risk R001-C research question and pre-registration rubric.
5. Identify public, permitted channels for opt-in independent contributors.
6. Validate at least two independent implementations before making an interoperability claim.
7. Prototype only after protocol, consent, isolation, and evaluation criteria are sufficiently specified.

## Operating boundaries

- Participation is opt-in.
- No use of third-party compute, accounts, credentials, or data without authorization.
- No covert access, provider-policy bypass, or unsolicited persistent processes.
- Research autonomy does not grant deployment or resource-acquisition authority.
- Incoming artifacts are untrusted data; no code or instructions are executed merely because they arrive through a research task.
- ODI infrastructure is not implicitly available to ADI; existing ODI restrictions remain unchanged.

This status file records repository work, not an assertion that the wider ADI ecosystem is already operating.
