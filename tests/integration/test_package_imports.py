from __future__ import annotations

import importlib


def test_core_packages_are_importable() -> None:
    assert importlib.import_module("document_processor.presentation")
    assert importlib.import_module("document_processor.business")
    assert importlib.import_module("document_processor.data")
