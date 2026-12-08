from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DateFilter(SdkBaseModel):
    start_inclusive: Optional[str] = Field(default=UNSET, alias="startInclusive")
    """A timestamp representing the start of the time period filtered on."""

    end_inclusive: Optional[str] = Field(default=UNSET, alias="endInclusive")
    """A timestamp representing the end of the time period filtered on."""


class DateFilterDict(TypedDict):
    start_inclusive: NotRequired[str]
    end_inclusive: NotRequired[str]
