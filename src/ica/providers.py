from __future__ import annotations

import json
import os
from abc import ABC, abstractmethod
from typing import Any


class AnalysisProvider(ABC):
    name: str

    @abstractmethod
    def analyze(self, *, system: str, payload: dict[str, Any]) -> dict[str, Any]:
        raise NotImplementedError


class DeterministicProvider(AnalysisProvider):
    """Offline provider. Skills perform deterministic domain calculations."""

    name = "deterministic"

    def analyze(self, *, system: str, payload: dict[str, Any]) -> dict[str, Any]:
        return {"mode": "deterministic", "system": system, "payload": payload}


class OpenAIProvider(AnalysisProvider):
    name = "openai"

    def __init__(self, model: str):
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError("Install the optional OpenAI dependency: pip install -e '.[openai]'") from exc
        if not os.environ.get("OPENAI_API_KEY"):
            raise RuntimeError("OPENAI_API_KEY is required")
        self.client = OpenAI()
        self.model = model

    def analyze(self, *, system: str, payload: dict[str, Any]) -> dict[str, Any]:
        response = self.client.responses.create(
            model=self.model,
            instructions=system,
            input=(
                "Return only valid JSON. Analyze this synthetic investment opportunity: "
                + json.dumps(payload)
            ),
        )
        try:
            return json.loads(response.output_text)
        except json.JSONDecodeError as exc:
            raise RuntimeError("Model response was not valid JSON") from exc
