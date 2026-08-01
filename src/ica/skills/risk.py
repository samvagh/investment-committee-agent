from ica.models import Evidence, Finding, Opportunity, SkillResult
from ica.providers import AnalysisProvider
from ica.skills.base import Skill


class RiskSkill(Skill):
    name = "risk_assessment"

    def run(self, opportunity: Opportunity, provider: AnalysisProvider) -> SkillResult:
        concentration = opportunity.customer_concentration_pct
        risk_penalty = max(0, concentration - 20) / 8 + max(0, opportunity.leverage_x - 4.5)
        score = max(0.0, min(10.0, 9 - risk_penalty))
        findings = [Finding(skill=self.name, category="customer_concentration", statement=f"Largest-customer concentration is {concentration:.1f}% of revenue.", severity="HIGH" if concentration >= 30 else "MEDIUM" if concentration >= 20 else "LOW", confidence=0.9, evidence=[Evidence(source_id="commercial_dd", excerpt=opportunity.source_notes.get("customers", "Synthetic concentration estimate"), quality=0.75)], action="Obtain retention evidence and model loss of the largest customer." if concentration >= 20 else None)]
        return SkillResult(skill_name=self.name, skill_version=self.version, score=score, summary="Ranks financial and commercial risks.", findings=findings)
