from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .usage_total import UsageTotal, UsageTotalDict


class ListUsageTotalsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""

    totals: Optional[list[UsageTotal]] = UNSET
    """An object with details on the total usage for the requested account."""


class ListUsageTotalsResponseDict(TypedDict):
    next_token: NotRequired[str]
    totals: NotRequired[list[UsageTotalDict]]
