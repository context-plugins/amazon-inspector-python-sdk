from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DurationRange(SdkBaseModel):
    min_seconds: Optional[int] = Field(default=UNSET, alias="minSeconds")
    """The minimum value of the duration range. Must be greater than zero."""

    max_seconds: Optional[int] = Field(default=UNSET, alias="maxSeconds")
    """The maximum value of the duration range. Must be less than or equal to 604800 seconds (1 week)."""


class DurationRangeDict(TypedDict):
    min_seconds: NotRequired[int]
    max_seconds: NotRequired[int]
