# Investment Committee Agent

A reference implementation showing how to design, build, evaluate, and govern an **agentic AI system for alternative asset management**.

The system does not automate investment approval. It augments human investment committees by routing an opportunity through a reusable **skill library**, collecting evidence-backed findings, applying deterministic controls, and producing an auditable recommendation.

## What this demonstrates

- Domain-driven agent and skill design
- Planner/orchestrator implementation
- Structured outputs and typed contracts
- Provider abstraction with an offline deterministic model
- Optional LLM integration
- Evidence lineage and audit logs
- Human-in-the-loop decision controls
- Guardrails and policy checks
- Evaluation harness and test cases
- CI, documentation, threat model, and deployment roadmap

## Demo outcome

Given a synthetic private-equity opportunity, the agent executes:

1. Market assessment
2. Financial quality review
3. Valuation review
4. Risk assessment
5. Missing-diligence analysis
6. IC challenge questions
7. Recommendation synthesis
8. Human approval gate

The default demo is deterministic and runs without proprietary data, an API key, or internet access.

## Architecture

```mermaid
flowchart TD
    U[Investment Professional] --> I[Opportunity Intake]
    I --> P[Policy-aware Planner]
    P --> M[Market Skill]
    P --> F[Financial Skill]
    P --> V[Valuation Skill]
    P --> R[Risk Skill]
    P --> D[Diligence Skill]
    M --> S[Recommendation Synthesizer]
    F --> S
    V --> S
    R --> S
    D --> S
    S --> G[Deterministic Guardrails]
    G --> H[Human IC Decision]
    P --> A[Audit & Trace Store]
    S --> A
    G --> A
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
ica run --input data/sample_opportunity.yaml --output output/report.json
ica evaluate --dataset evals/golden_cases.yaml
pytest
```

## Optional OpenAI provider

```bash
pip install -e ".[openai]"
export OPENAI_API_KEY="..."
ica run --provider openai --model YOUR_MODEL --input data/sample_opportunity.yaml
```

The OpenAI adapter uses the Responses API. The domain layer remains provider-independent so a regulated institution can substitute Azure OpenAI, an internal model gateway, or another approved provider.

## Repository map

```text
src/ica/
  models.py            Typed domain and agent contracts
  planner.py           Skill selection policy
  orchestrator.py      Workflow execution and trace capture
  providers.py         Deterministic and optional LLM providers
  guardrails.py        Deterministic controls
  recommendation.py    Final decision synthesis
  skills/              Reusable investment-analysis skills
data/                   Synthetic demonstration inputs
evals/                  Golden evaluation cases
engineering/            ADRs, controls, threat model, and roadmap
tests/                   Unit and integration tests
docs/                    Architecture and publication material
```

## Design principles

**Human accountability.** The system can recommend only `APPROVE_WITH_CONDITIONS`, `DEFER`, or `REJECT`. Final approval belongs to named committee members.

**Evidence before opinion.** Every material finding carries source references and an evidence-quality score.

**Deterministic controls around probabilistic reasoning.** Required fields, concentration thresholds, leverage limits, unsupported claims, and missing evidence are checked in code.

**Skills over monolithic prompts.** Each skill has a narrow purpose, input contract, output contract, version, tests, and evaluation criteria.

**Auditability.** Every run records the plan, invoked skills, versions, findings, control results, timestamps, and recommendation.

## Important limitation

This repository is an educational reference architecture using synthetic data. It is not investment advice, does not validate source-document authenticity, and must not be used to approve or execute investments without institutional controls and qualified human review.
