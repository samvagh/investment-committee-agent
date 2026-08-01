import pytest
from pydantic import ValidationError
from ica.models import Opportunity


def test_rejects_inconsistent_multiple():
    with pytest.raises(ValidationError):
        Opportunity(opportunity_id="x", name="x", strategy="x", sector="x", geography="x", enterprise_value_m=100, revenue_m=50, ebitda_m=10, debt_m=0, revenue_growth_pct=1, entry_multiple_x=20, customer_concentration_pct=1, market_growth_pct=1, expected_hold_years=5, expected_exit_multiple_x=10)
