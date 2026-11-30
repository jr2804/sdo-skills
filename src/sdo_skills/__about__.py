"""Version information for SDO Skills."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

__title__ = "sdo_skills"
__description__ = "Portable agent skills for writing standards contributions and deliverables (ETSI, 3GPP, ITU-T)"
__author__ = "Jan.Reimes"
__email__ = "jan.reimes@head-acoustics.com"
__license__ = "MIT"
__copyright__ = "Copyright 2026, Jan.Reimes"

try:
    __version__ = version("sdo-skills")
except PackageNotFoundError:  # pragma: no cover - installed packages always have metadata
    __version__ = "0.0.0"  # Fallback for development mode
