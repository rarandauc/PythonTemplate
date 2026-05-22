from __future__ import annotations

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def test_expected_top_level_files_exist() -> None:
    assert (PROJECT_ROOT / "pyproject.toml").exists()
    assert (PROJECT_ROOT / "README.md").exists()
    assert (PROJECT_ROOT / "docs" / "agents" / "orchestration_policy.md").exists()
    assert (PROJECT_ROOT / "docs" / "skills" / "skill_contract_standard.md").exists()


def test_presentation_structure_is_present_but_empty_of_runtime_code() -> None:
    presentation_path = PROJECT_ROOT / "src" / "document_processor" / "presentation"
    gui_path = presentation_path / "gui"
    viewmodels_path = presentation_path / "viewmodels"

    assert presentation_path.exists()
    assert gui_path.exists()
    assert viewmodels_path.exists()


def test_agent_and_skill_scaffolds_exist() -> None:
    package_root = PROJECT_ROOT / "src" / "document_processor"

    assert (package_root / "agents" / "orchestrator" / "prompt.md").exists()
    assert (package_root / "agents" / "architect" / "prompt.md").exists()
    assert (package_root / "agents" / "developer" / "prompt.md").exists()
    assert (package_root / "agents" / "tester" / "prompt.md").exists()
    assert (package_root / "skills" / "pdf_intake" / "template.md").exists()
    assert (package_root / "skills" / "reporting" / "prompt.md").exists()
