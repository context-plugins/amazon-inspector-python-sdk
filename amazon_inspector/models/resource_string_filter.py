from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceStringFilter(SdkBaseModel):
    comparison: str
    """The filter's comparison."""

    value: str
    """The filter's value."""


class ResourceStringFilterDict(TypedDict):
    comparison: str
    value: str
