from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Protocol


@dataclass(slots=True, frozen=True)
class ExtractedTextBlock:
    page_number: int
    text: str


@dataclass(slots=True, frozen=True)
class ExtractedPdfContent:
    source_path: Path
    blocks: tuple[ExtractedTextBlock, ...] = field(default_factory=tuple)


class PdfSourceReader(Protocol):
    async def read(self, source_path: Path) -> bytes: ...


class PdfTextExtractor(Protocol):
    async def extract(self, source_path: Path) -> ExtractedPdfContent: ...

