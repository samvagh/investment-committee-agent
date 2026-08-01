# Skill library specification

Every skill must declare:

- Business purpose and accountable owner
- Input and output schema
- Version and change history
- Approved evidence sources
- Deterministic calculations
- Model prompt, when applicable
- Failure modes and fallback behavior
- Unit tests and golden evaluation cases
- Performance, quality, cost, and risk metrics

## Current skills

| Skill | Purpose | Deterministic controls | Future extension |
|---|---|---|---|
| Market analysis | Assess structural attractiveness | Market-growth scoring | Public-data retrieval and comparable markets |
| Financial quality | Review margins, growth, leverage | Formula checks and leverage bands | QoE normalization and covenant analysis |
| Valuation review | Test entry/exit assumptions | Multiple-expansion detection | LBO sensitivities and comparable transactions |
| Risk assessment | Surface concentrated exposures | Concentration thresholds | Risk taxonomy and scenario simulation |
| Diligence completeness | Enforce required workstreams | Policy checklist | Workflow status and sign-off validation |
