"""Smoke tests for the generated package scaffold."""

from __future__ import annotations


import sdo_skills
from sdo_skills import __about__



def test_package_exposes_version() -> None:
    """Importing the package and its metadata module must work."""
    assert sdo_skills.__version__
    assert __about__.__title__ == "sdo_skills"



