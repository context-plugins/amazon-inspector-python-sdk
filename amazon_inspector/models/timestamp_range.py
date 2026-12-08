from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TimestampRange(SdkBaseModel):
    begin_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="beginDate")
    """The minimum value of the timestamp range."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endDate")
    """The maximum value of the timestamp range."""


class TimestampRangeDict(TypedDict):
    begin_date: NotRequired[RFC3339DateTime]
    end_date: NotRequired[RFC3339DateTime]
