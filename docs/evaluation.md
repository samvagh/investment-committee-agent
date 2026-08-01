# Evaluation strategy

## Offline metrics

- Required-workstream recall
- Material-risk recall
- Unsupported-claim rate
- Evidence precision and citation validity
- Recommendation agreement with expert labels
- Stability across repeated runs
- Skill execution success rate
- Latency and cost per review

## Online metrics

- IC preparation time
- Human edit distance
- Override rate and rationale
- Diligence questions surfaced earlier
- User adoption and abandonment
- Incidents, access violations, and policy exceptions

## Release gate example

A release fails when any critical-risk case is missed, citation validity is below 98%, required-workstream recall is below 100%, or recommendation agreement drops more than five percentage points from the approved baseline.
