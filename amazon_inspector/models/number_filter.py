from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NumberFilter(SdkBaseModel):
    upper_inclusive: Optional[float] = Field(default=UNSET, alias="upperInclusive")
    """The highest number to be included in the filter."""

    lower_inclusive: Optional[float] = Field(default=UNSET, alias="lowerInclusive")
    """The lowest number to be included in the filter."""


class NumberFilterDict(TypedDict):
    upper_inclusive: NotRequired[float]
    lower_inclusive: NotRequired[float]
