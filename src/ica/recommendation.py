from ica.models import Finding, Opportunity, Recommendation, SkillResult


def synthesize(opportunity: Opportunity, results: list[SkillResult], conditions: list[str]) -> tuple[Recommendation, float, float, str, list[str]]:
    weights = {"market_analysis": 0.15, "financial_quality": 0.25, "valuation_review": 0.2, "risk_assessment": 0.2, "diligence_completeness": 0.2}
    overall = sum(r.score * weights.get(r.skill_name, 0) for r in results)
    findings: list[Finding] = [f for r in results for f in r.findings]
    critical = sum(f.severity == "CRITICAL" for f in findings)
    high = sum(f.severity == "HIGH" for f in findings)
    evidence_scores = [e.quality for f in findings for e in f.evidence]
    confidence = min(0.98, (sum(evidence_scores) / len(evidence_scores)) if evidence_scores else 0.0)
    if critical or overall < 4.5:
        recommendation = Recommendation.REJECT
    elif conditions or high >= 2 or overall < 7:
        recommendation = Recommendation.DEFER if any(f.category == "missing_diligence" for f in findings) else Recommendation.APPROVE_WITH_CONDITIONS
    else:
        recommendation = Recommendation.APPROVE_WITH_CONDITIONS
        conditions.append("Obtain formal human Investment Committee approval")
    challenges = [
        "What breaks first in the downside case, and how much liquidity remains?",
        "Which underwriting assumption has the weakest independent evidence?",
        "What must be true for the exit case without multiple expansion?",
    ]
    summary = f"The opportunity scored {overall:.1f}/10. The system identified {high} high-severity findings and {len(conditions)} required conditions. This is an advisory output for human review."
    return recommendation, round(overall, 2), round(confidence, 2), summary, challenges
