from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CoverageStringFilter(SdkBaseModel):
    comparison: str
    """The operator to compare strings on."""

    value: str
    """The value to compare strings on."""


class CoverageStringFilterDict(TypedDict):
    comparison: str
    value: str
