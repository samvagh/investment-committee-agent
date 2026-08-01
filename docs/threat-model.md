# Threat model

| Threat | Example | Control |
|---|---|---|
| Prompt injection | A document instructs the model to ignore policy | Treat documents as data; isolate instructions; tool allowlists |
| Data leakage | Confidential deal data appears in logs | Redaction, private endpoints, retention controls, no-training contracts |
| Unauthorized retrieval | User accesses another deal | ACL propagation and authorization at retrieval time |
| Hallucinated evidence | Agent invents a source | Evidence objects require source IDs; unsupported material findings are blocked |
| Model drift | Upgrade changes recommendations | Version pinning, golden-set regression, approval gates |
| Automation bias | Users accept output uncritically | Explicit advisory labeling, challenge workflow, human sign-off |
| Tool abuse | Agent sends email or changes systems | Read-only tools by default; scoped service identities; approval for writes |
