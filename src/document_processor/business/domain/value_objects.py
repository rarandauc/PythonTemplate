from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from document_processor.shared.exceptions.validation import ValidationError


@dataclass(slots=True, frozen=True)
class DocumentReference:
    document_id: str
    source_path: Path

    def __post_init__(self) -> None:
        if not self.document_id.strip():
            raise ValidationError("document_id must not be empty.")
        if self.source_path.suffix.lower() != ".pdf":
            raise ValidationError("source_path must point to a PDF file.")


@dataclass(slots=True, frozen=True)
class ConfidenceScore:
    value: float

    def __post_init__(self) -> None:
        if not 0.0 <= self.value <= 1.0:
            raise ValidationError("Confidence score must be between 0.0 and 1.0.")

