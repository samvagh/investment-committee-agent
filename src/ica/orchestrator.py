from ica.guardrails import apply_guardrails
from ica.models import ICReport, Opportunity, RunTrace
from ica.planner import PolicyPlanner
from ica.providers import AnalysisProvider
from ica.recommendation import synthesize
from ica.skills.diligence import DiligenceSkill
from ica.skills.financial import FinancialSkill
from ica.skills.market import MarketSkill
from ica.skills.risk import RiskSkill
from ica.skills.valuation import ValuationSkill


class InvestmentCommitteeOrchestrator:
    def __init__(self, provider: AnalysisProvider):
        self.provider = provider
        self.planner = PolicyPlanner()
        self.skills = {s.name: s for s in [MarketSkill(), FinancialSkill(), ValuationSkill(), RiskSkill(), DiligenceSkill()]}

    def run(self, opportunity: Opportunity) -> ICReport:
        plan = self.planner.create_plan(opportunity)
        trace = RunTrace(opportunity_id=opportunity.opportunity_id, provider=self.provider.name, plan=plan)
        for skill_name in plan:
            trace.results.append(self.skills[skill_name].run(opportunity, self.provider))
        findings = [f for result in trace.results for f in result.findings]
        events, conditions = apply_guardrails(opportunity, findings)
        trace.guardrail_events.extend(events)
        recommendation, score, confidence, summary, questions = synthesize(opportunity, trace.results, conditions)
        return ICReport(run_id=trace.run_id, opportunity_id=opportunity.opportunity_id, recommendation=recommendation, overall_score=score, confidence=confidence, executive_summary=summary, conditions=conditions, challenge_questions=questions, findings=findings, trace=trace)
