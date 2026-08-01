from abc import ABC, abstractmethod

from ica.models import Opportunity, SkillResult
from ica.providers import AnalysisProvider


class Skill(ABC):
    name: str
    version: str = "1.0.0"

    @abstractmethod
    def run(self, opportunity: Opportunity, provider: AnalysisProvider) -> SkillResult:
        raise NotImplementedError
