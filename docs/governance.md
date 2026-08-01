# AI governance and control framework

## Decision rights

- The agent may analyze, summarize, challenge, and recommend.
- The agent may not approve, commit capital, contact counterparties, modify source records, or execute transactions.
- A named human remains accountable for every final decision.

## Key controls

1. **Data:** classification, least privilege, retention, consent, DLP, and source lineage.
2. **Model:** approved-model inventory, version pinning, change control, red-team testing, and fallback.
3. **Application:** schema validation, prompt-injection defenses, tool allowlists, and output filtering.
4. **Decision:** confidence thresholds, evidence minimums, override capture, and human approval.
5. **Operations:** monitoring, incident response, rollback, business continuity, and periodic recertification.

## Audit record

Each run stores opportunity ID, user, timestamp, model/provider, plan, skill versions, evidence, findings, guardrail events, recommendation, human disposition, and override rationale.
