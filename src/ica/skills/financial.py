from ica.models import Evidence, Finding, Opportunity, SkillResult
from ica.providers import AnalysisProvider
from ica.skills.base import Skill


class FinancialSkill(Skill):
    name = "financial_quality"

    def run(self, opportunity: Opportunity, provider: AnalysisProvider) -> SkillResult:
        margin = opportunity.ebitda_margin_pct
        leverage = opportunity.leverage_x
        score = max(0.0, min(10.0, 5 + margin / 10 + opportunity.revenue_growth_pct / 10 - max(0, leverage - 4)))
        findings = [
            Finding(skill=self.name, category="margin", statement=f"EBITDA margin is {margin:.1f}%.", severity="LOW" if margin >= 20 else "MEDIUM", confidence=0.98, evidence=[Evidence(source_id="financials", excerpt=f"Revenue {opportunity.revenue_m}; EBITDA {opportunity.ebitda_m}", quality=0.95)]),
            Finding(skill=self.name, category="leverage", statement=f"Debt leverage is {leverage:.1f}x EBITDA.", severity="HIGH" if leverage > 6 else "MEDIUM" if leverage > 4.5 else "LOW", confidence=0.98, evidence=[Evidence(source_id="financials", excerpt=f"Debt {opportunity.debt_m}; EBITDA {opportunity.ebitda_m}", quality=0.95)], action="Validate downside debt-service capacity." if leverage > 4.5 else None),
        ]
        return SkillResult(skill_name=self.name, skill_version=self.version, score=score, summary="Evaluates growth, margin quality, and leverage.", findings=findings, metadata={"ebitda_margin_pct": margin, "leverage_x": leverage})
