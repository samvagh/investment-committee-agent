from ica.models import Evidence, Finding, Opportunity, SkillResult
from ica.providers import AnalysisProvider
from ica.skills.base import Skill


class ValuationSkill(Skill):
    name = "valuation_review"

    def run(self, opportunity: Opportunity, provider: AnalysisProvider) -> SkillResult:
        expansion = opportunity.expected_exit_multiple_x - opportunity.entry_multiple_x
        score = max(0.0, min(10.0, 7 - max(0, opportunity.entry_multiple_x - 10) / 2 - max(0, expansion) * 1.5))
        severity = "HIGH" if expansion > 1 else "MEDIUM" if expansion > 0 else "LOW"
        findings = [Finding(skill=self.name, category="multiple_assumption", statement=f"Underwriting assumes {expansion:+.1f}x multiple change from entry to exit.", severity=severity, confidence=0.95, evidence=[Evidence(source_id="underwriting", excerpt=f"Entry {opportunity.entry_multiple_x}x; exit {opportunity.expected_exit_multiple_x}x", quality=0.9)], action="Re-run returns with flat and contracting exit multiples." if expansion > 0 else None)]
        return SkillResult(skill_name=self.name, skill_version=self.version, score=score, summary="Tests entry valuation and exit-multiple dependency.", findings=findings)
