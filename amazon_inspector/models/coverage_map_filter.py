from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoverageMapFilter(SdkBaseModel):
    comparison: str
    """The operator to compare coverage on."""

    key: str
    """The tag key associated with the coverage map filter."""

    value: Optional[str] = UNSET
    """The tag value associated with the coverage map filter."""


class CoverageMapFilterDict(TypedDict):
    comparison: str
    key: str
    value: NotRequired[str]
