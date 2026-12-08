from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StringFilter(SdkBaseModel):
    comparison: str
    """The operator to use when comparing values in the filter."""

    value: str
    """The value to filter on."""


class StringFilterDict(TypedDict):
    comparison: str
    value: str
