from __future__ import annotations

from dataclasses import dataclass, field

from document_processor.shared.exceptions.validation import ValidationError


@dataclass(slots=True, frozen=True)
class ServiceRecord:
    service_name: str
    service_category: str
    evidence_snippets: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        if not self.service_name.strip():
            raise ValidationError("service_name must not be empty.")
        if not self.service_category.strip():
            raise ValidationError("service_category must not be empty.")


@dataclass(slots=True, frozen=True)
class CustomerProfile:
    customer_id: str
    full_name: str
    segment: str
    subscribed_services: tuple[ServiceRecord, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        if not self.customer_id.strip():
            raise ValidationError("customer_id must not be empty.")
        if not self.full_name.strip():
            raise ValidationError("full_name must not be empty.")
        if not self.segment.strip():
            raise ValidationError("segment must not be empty.")


@dataclass(slots=True, frozen=True)
class AnalysisEvidence:
    source_reference: str
    extracted_text: str

    def __post_init__(self) -> None:
        if not self.source_reference.strip():
            raise ValidationError("source_reference must not be empty.")
        if not self.extracted_text.strip():
            raise ValidationError("extracted_text must not be empty.")

