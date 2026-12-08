from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MapFilter(SdkBaseModel):
    comparison: str
    """The operator to use when comparing values in the filter."""

    key: str
    """The tag key used in the filter."""

    value: Optional[str] = UNSET
    """The tag value used in the filter."""


class MapFilterDict(TypedDict):
    comparison: str
    key: str
    value: NotRequired[str]
