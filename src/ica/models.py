from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field, model_validator


class Recommendation(str, Enum):
    APPROVE_WITH_CONDITIONS = "APPROVE_WITH_CONDITIONS"
    DEFER = "DEFER"
    REJECT = "REJECT"


class Evidence(BaseModel):
    source_id: str
    excerpt: str
    quality: float = Field(ge=0, le=1)


class Finding(BaseModel):
    skill: str
    category: str
    statement: str
    severity: str = Field(pattern="^(LOW|MEDIUM|HIGH|CRITICAL)$")
    confidence: float = Field(ge=0, le=1)
    evidence: list[Evidence] = Field(default_factory=list)
    action: str | None = None

    @property
    def supported(self) -> bool:
        return bool(self.evidence) and max(e.quality for e in self.evidence) >= 0.5


class Opportunity(BaseModel):
    opportunity_id: str
    name: str
    strategy: str
    sector: str
    geography: str
    enterprise_value_m: float = Field(gt=0)
    revenue_m: float = Field(gt=0)
    ebitda_m: float = Field(gt=0)
    debt_m: float = Field(ge=0)
    revenue_growth_pct: float
    entry_multiple_x: float = Field(gt=0)
    customer_concentration_pct: float = Field(ge=0, le=100)
    market_growth_pct: float
    expected_hold_years: int = Field(gt=0, le=15)
    expected_exit_multiple_x: float = Field(gt=0)
    diligence_completed: list[str] = Field(default_factory=list)
    source_notes: dict[str, str] = Field(default_factory=dict)

    @model_validator(mode="after")
    def validate_financial_consistency(self) -> "Opportunity":
        implied_multiple = self.enterprise_value_m / self.ebitda_m
        if abs(implied_multiple - self.entry_multiple_x) > 1.5:
            raise ValueError("entry_multiple_x is materially inconsistent with EV / EBITDA")
        return self

    @property
    def leverage_x(self) -> float:
        return self.debt_m / self.ebitda_m

    @property
    def ebitda_margin_pct(self) -> float:
        return 100 * self.ebitda_m / self.revenue_m


class SkillResult(BaseModel):
    skill_name: str
    skill_version: str
    score: float = Field(ge=0, le=10)
    summary: str
    findings: list[Finding]
    metadata: dict[str, Any] = Field(default_factory=dict)


class RunTrace(BaseModel):
    run_id: str = Field(default_factory=lambda: str(uuid4()))
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    opportunity_id: str
    provider: str
    plan: list[str]
    results: list[SkillResult] = Field(default_factory=list)
    guardrail_events: list[str] = Field(default_factory=list)


class ICReport(BaseModel):
    run_id: str
    opportunity_id: str
    recommendation: Recommendation
    overall_score: float = Field(ge=0, le=10)
    confidence: float = Field(ge=0, le=1)
    executive_summary: str
    conditions: list[str]
    challenge_questions: list[str]
    findings: list[Finding]
    human_approval_required: bool = True
    trace: RunTrace
