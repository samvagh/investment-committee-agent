import yaml
from pathlib import Path

from ica.models import Opportunity, Recommendation
from ica.orchestrator import InvestmentCommitteeOrchestrator
from ica.providers import DeterministicProvider


def test_sample_run_is_auditable():
    data = yaml.safe_load(Path("data/sample_opportunity.yaml").read_text())
    report = InvestmentCommitteeOrchestrator(DeterministicProvider()).run(Opportunity.model_validate(data))
    assert report.recommendation == Recommendation.DEFER
    assert report.human_approval_required is True
    assert len(report.trace.results) == 5
    assert "Required diligence is incomplete" in report.trace.guardrail_events
    assert all(f.evidence for f in report.findings)
