"""Regression tests for the published skillsets-mcp configuration."""

from __future__ import annotations

import tomllib
from pathlib import Path

SKILLSETS_DIR = Path(__file__).parents[1] / "skillsets"
ALLOWED_KEYS = {"sources", "include", "title", "description"}


def test_skillsets_use_the_current_grammar() -> None:
    """Every file uses the [skillsets.<name>] grammar, with valid includes."""
    declared = _declared()
    if not {"common", "etsi", "etsi-tools", "3gpp", "itut"} <= set(declared):
        msg = f"missing expected skillsets: {sorted(declared)}"
        raise AssertionError(msg)
    for name, table in declared.items():
        unknown = set(table) - ALLOWED_KEYS
        if unknown:
            msg = f"skillset {name!r} has unknown key(s): {sorted(unknown)}"
            raise AssertionError(msg)
        if "sources" not in table and "include" not in table:
            msg = f"skillset {name!r} needs 'sources', 'include', or both"
            raise AssertionError(msg)
        includes = table.get("include", [])
        if not isinstance(includes, list):
            msg = f"skillset {name!r}: 'include' must be a list"
            raise AssertionError(msg)
        for child in includes:
            if child not in declared:
                msg = f"skillset {name!r} includes unknown skillset {child!r}"
                raise AssertionError(msg)
        sources = table.get("sources", [])
        if not isinstance(sources, list):
            msg = f"skillset {name!r}: 'sources' must be a list"
            raise AssertionError(msg)
        for entry in sources:
            locator = _locator(entry)
            if not locator.startswith("gh:") and "://" not in locator and not locator.startswith("git@"):
                msg = f"skillset {name!r}: source {locator!r} needs an explicit backend prefix such as 'gh:'"
                raise AssertionError(msg)


def _locator(entry: object) -> str:
    if isinstance(entry, str):
        return entry
    if isinstance(entry, dict):
        path = entry.get("path")
        if isinstance(path, str):
            return path
    msg = f"source must be a string or a table with 'path', got {entry!r}"
    raise AssertionError(msg)


def _declared() -> dict[str, dict[str, object]]:
    declared: dict[str, dict[str, object]] = {}
    for path in sorted(SKILLSETS_DIR.glob("*.toml")):
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        if set(data) != {"skillsets"}:
            msg = f"{path.name}: expected only [skillsets.<name>] tables, got {sorted(data)}"
            raise AssertionError(msg)
        for name, table in data["skillsets"].items():
            if name in declared:
                msg = f"skillset {name!r} is declared more than once"
                raise AssertionError(msg)
            if not isinstance(table, dict):
                msg = f"skillset {name!r} is not a table"
                raise AssertionError(msg)
            declared[name] = table
    return declared
