from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .on_demand_scan import OnDemandScan, OnDemandScanDict


class ListOnDemandScansResponse(SdkBaseModel):
    items: list[OnDemandScan]
    """The list of on-demand scans that match the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token to use in a subsequent request to retrieve the next page of results. This field is absent when
    there are no more results."""


class ListOnDemandScansResponseDict(TypedDict):
    items: list[OnDemandScanDict]
    next_token: NotRequired[str]
