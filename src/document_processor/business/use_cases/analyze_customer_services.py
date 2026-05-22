from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Protocol


@dataclass(slots=True, frozen=True)
class AnalyzeCustomerServicesRequest:
    pdf_path: Path
    correlation_id: str


@dataclass(slots=True, frozen=True)
class AnalyzeCustomerServicesResponse:
    customer_id: str
    customer_name: str
    segment: str
    services: tuple[str, ...] = field(default_factory=tuple)
    findings: tuple[str, ...] = field(default_factory=tuple)
    confidence: float = 0.0


class AnalyzeCustomerServicesUseCase(Protocol):
    async def execute(
        self,
        request: AnalyzeCustomerServicesRequest,
    ) -> AnalyzeCustomerServicesResponse: ...

