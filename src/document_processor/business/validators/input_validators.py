from __future__ import annotations

from pathlib import Path

from document_processor.shared.exceptions.validation import ValidationError


def validate_pdf_path(pdf_path: Path) -> None:
    if pdf_path.suffix.lower() != ".pdf":
        raise ValidationError("Only .pdf files are allowed.")
    if not pdf_path.name.strip():
        raise ValidationError("The PDF path must include a file name.")


def validate_correlation_id(correlation_id: str) -> None:
    if not correlation_id.strip():
        raise ValidationError("correlation_id must not be empty.")

