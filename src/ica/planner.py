from ica.models import Opportunity


class PolicyPlanner:
    """A deterministic planner is easier to test and defend than free-form LLM planning."""

    base_plan = ["market_analysis", "financial_quality", "valuation_review", "risk_assessment", "diligence_completeness"]

    def create_plan(self, opportunity: Opportunity) -> list[str]:
        # Extension point: add strategy-specific skills for credit, real estate, or infrastructure.
        return list(self.base_plan)
