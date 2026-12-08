from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CisNumberFilter(SdkBaseModel):
    upper_inclusive: Optional[int] = Field(default=UNSET, alias="upperInclusive")
    """The CIS number filter's upper inclusive."""

    lower_inclusive: Optional[int] = Field(default=UNSET, alias="lowerInclusive")
    """The CIS number filter's lower inclusive."""


class CisNumberFilterDict(TypedDict):
    upper_inclusive: NotRequired[int]
    lower_inclusive: NotRequired[int]
