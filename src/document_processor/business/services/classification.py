from __future__ import annotations

from typing import Protocol

from document_processor.business.domain.entities import (
    AnalysisEvidence,
    CustomerProfile,
)
from document_processor.business.domain.value_objects import ConfidenceScore


class CustomerAnalysisService(Protocol):
    async def analyze_customer(
        self,
        evidence: tuple[AnalysisEvidence, ...],
    ) -> CustomerProfile: ...


class ServiceClassificationService(Protocol):
    async def classify_services(
        self,
        evidence: tuple[AnalysisEvidence, ...],
    ) -> tuple[str, ...]: ...


class ConfidenceScoringService(Protocol):
    async def score(
        self,
        evidence: tuple[AnalysisEvidence, ...],
    ) -> ConfidenceScore: ...

