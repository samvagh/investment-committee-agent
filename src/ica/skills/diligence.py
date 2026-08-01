from ica.models import Evidence, Finding, Opportunity, SkillResult
from ica.providers import AnalysisProvider
from ica.skills.base import Skill


class DiligenceSkill(Skill):
    name = "diligence_completeness"
    required = {"commercial", "financial", "legal", "tax", "cyber", "technology", "management"}

    def run(self, opportunity: Opportunity, provider: AnalysisProvider) -> SkillResult:
        completed = {x.lower() for x in opportunity.diligence_completed}
        missing = sorted(self.required - completed)
        score = 10 * (len(self.required) - len(missing)) / len(self.required)
        findings = []
        for item in missing:
            findings.append(Finding(skill=self.name, category="missing_diligence", statement=f"{item.title()} diligence is incomplete.", severity="HIGH" if item in {"legal", "cyber", "financial"} else "MEDIUM", confidence=1.0, evidence=[Evidence(source_id="diligence_tracker", excerpt=f"Completed: {sorted(completed)}", quality=1.0)], action=f"Complete and approve {item} diligence before final decision."))
        if not missing:
            findings.append(Finding(skill=self.name, category="diligence_status", statement="All required diligence workstreams are marked complete.", severity="LOW", confidence=1.0, evidence=[Evidence(source_id="diligence_tracker", excerpt="All required workstreams complete", quality=1.0)]))
        return SkillResult(skill_name=self.name, skill_version=self.version, score=score, summary="Checks required workstreams against policy.", findings=findings, metadata={"missing": missing})
