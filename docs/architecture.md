# Architecture and implementation decisions

## Layers

1. **Experience:** CLI today; web UI or workflow integration later.
2. **Orchestration:** deterministic planner and explicit skill registry.
3. **Skills:** narrowly scoped, versioned analytical capabilities.
4. **Model gateway:** provider abstraction for approved models.
5. **Controls:** validation, evidence requirements, thresholds, and human approval.
6. **Observability:** full trace of plan, skill versions, findings, and control events.

## Why deterministic planning

Investment workflows are policy-heavy. A deterministic planner gives reviewers a known execution path, makes regression testing straightforward, and avoids allowing an LLM to silently omit a required workstream. LLM-based planning can be introduced later behind a policy validator.

## Production target state

- Document ingestion with malware scanning and classification
- Entitlement-aware retrieval with document-level ACL propagation
- Approved model gateway with prompt and model versioning
- Durable workflow engine and retry semantics
- Immutable audit storage
- Evaluation service with golden sets and human adjudication
- Secrets manager, private networking, encryption, and DLP
- Human approval integrated with the firm's deal workflow
