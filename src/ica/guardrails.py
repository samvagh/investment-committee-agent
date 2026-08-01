from ica.models import Finding, Opportunity


def apply_guardrails(opportunity: Opportunity, findings: list[Finding]) -> tuple[list[str], list[str]]:
    events: list[str] = []
    conditions: list[str] = []
    unsupported_high = [f for f in findings if f.severity in {"HIGH", "CRITICAL"} and not f.supported]
    if unsupported_high:
        events.append("Blocked unsupported high-severity findings from decision synthesis")
    if opportunity.leverage_x > 6:
        conditions.append("Reduce leverage or provide approved downside liquidity protection")
        events.append("Leverage threshold exceeded: 6.0x")
    if opportunity.customer_concentration_pct >= 30:
        conditions.append("Complete largest-customer retention and loss scenario analysis")
        events.append("Customer concentration threshold exceeded: 30%")
    if any(f.category == "missing_diligence" for f in findings):
        conditions.append("Close all required diligence workstreams")
        events.append("Required diligence is incomplete")
    return events, list(dict.fromkeys(conditions))
