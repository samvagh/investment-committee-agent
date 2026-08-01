from ica.models import Evidence, Finding, Opportunity, SkillResult
from ica.providers import AnalysisProvider
from ica.skills.base import Skill


class MarketSkill(Skill):
    name = "market_analysis"

    def run(self, opportunity: Opportunity, provider: AnalysisProvider) -> SkillResult:
        growth_score = min(10.0, max(0.0, 5 + opportunity.market_growth_pct / 3))
        findings = [
            Finding(
                skill=self.name,
                category="market_growth",
                statement=f"Underlying market growth is {opportunity.market_growth_pct:.1f}%.",
                severity="LOW" if opportunity.market_growth_pct >= 5 else "MEDIUM",
                confidence=0.9,
                evidence=[Evidence(source_id="market_note", excerpt=opportunity.source_notes.get("market", "Synthetic market estimate"), quality=0.7)],
            )
        ]
        return SkillResult(skill_name=self.name, skill_version=self.version, score=growth_score, summary="Assesses market attractiveness and structural growth.", findings=findings)
