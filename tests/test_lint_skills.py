"""Regression tests for the SKILL.md frontmatter linter."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

MODULE_NAME = "sdo_lint_skills"
SCRIPT = Path(__file__).parents[1] / "scripts" / "lint_skills.py"
_SPEC = importlib.util.spec_from_file_location(MODULE_NAME, SCRIPT)
if _SPEC is None or _SPEC.loader is None:
    raise RuntimeError(f"cannot load {SCRIPT}")
lint_skills = importlib.util.module_from_spec(_SPEC)
# Register before exec so dataclasses can resolve annotations through sys.modules.
sys.modules[MODULE_NAME] = lint_skills
_SPEC.loader.exec_module(lint_skills)


def test_apostrophe_in_single_quoted_description_fails(tmp_path: Path) -> None:
    """A scalar only a line splitter accepts must be a linter error, not silence."""
    skill_dir = tmp_path / "bad-skill"
    skill_dir.mkdir()
    (skill_dir / "SKILL.md").write_text(
        "---\nname: bad-skill\ndescription: 'Author's guide'\n---\n\n# Bad skill\n",
        encoding="utf-8",
    )

    messages = _run(skill_dir)

    if not any("frontmatter is not valid YAML" in message for message in messages):
        raise AssertionError(messages)


def test_escaped_apostrophe_in_single_quoted_description_stays_valid(tmp_path: Path) -> None:
    """The escaped form (doubled quote) is valid YAML and must not be flagged."""
    skill_dir = tmp_path / "good-skill"
    skill_dir.mkdir()
    (skill_dir / "SKILL.md").write_text(
        "---\nname: good-skill\ndescription: 'Author''s guide'\n---\n\n# Good skill\n",
        encoding="utf-8",
    )

    messages = _run(skill_dir)

    if messages:
        raise AssertionError(messages)


def _run(skill_dir: Path) -> list[str]:
    """Lint one skill directory and return the messages reported."""
    report = lint_skills.Report()
    lint_skills.check_skill(skill_dir, lint_skills.Context(skill_ids={skill_dir.name}, report=report))
    return [str(item["message"]) for item in report.items]
