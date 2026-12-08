from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.value_cis_security_level_filter import ValueCisSecurityLevelFilterOrStr


class CisSecurityLevelFilter(SdkBaseModel):
    comparison: Literal["EQUALS"] = "EQUALS"
    """The CIS security filter comparison value."""

    value: ValueCisSecurityLevelFilterOrStr
    """The CIS security filter value."""


class CisSecurityLevelFilterDict(TypedDict):
    comparison: Literal["EQUALS"]
    value: ValueCisSecurityLevelFilterOrStr
