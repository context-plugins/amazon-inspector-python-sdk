from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceMapFilter(SdkBaseModel):
    comparison: str
    """The filter's comparison."""

    key: str
    """The filter's key."""

    value: Optional[str] = UNSET
    """The filter's value."""


class ResourceMapFilterDict(TypedDict):
    comparison: str
    key: str
    value: NotRequired[str]
