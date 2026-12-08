from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.comparison import ComparisonOrStr


class CisStringFilter(SdkBaseModel):
    comparison: ComparisonOrStr
    """The comparison value of the CIS string filter."""

    value: str
    """The value of the CIS string filter."""


class CisStringFilterDict(TypedDict):
    comparison: ComparisonOrStr
    value: str
