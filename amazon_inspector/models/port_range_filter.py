from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PortRangeFilter(SdkBaseModel):
    begin_inclusive: Optional[int] = Field(default=UNSET, alias="beginInclusive")
    """The port number the port range begins at."""

    end_inclusive: Optional[int] = Field(default=UNSET, alias="endInclusive")
    """The port number the port range ends at."""


class PortRangeFilterDict(TypedDict):
    begin_inclusive: NotRequired[int]
    end_inclusive: NotRequired[int]
