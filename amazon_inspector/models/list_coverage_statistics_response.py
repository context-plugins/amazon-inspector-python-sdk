from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .counts import Counts, CountsDict


class ListCoverageStatisticsResponse(SdkBaseModel):
    counts_by_group: Optional[list[Counts]] = Field(default=UNSET, alias="countsByGroup")
    """An array with the number for each group."""

    total_counts: int = Field(alias="totalCounts")
    """The total number for all groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous
    request to continue listing results after the first page."""


class ListCoverageStatisticsResponseDict(TypedDict):
    counts_by_group: NotRequired[list[CountsDict]]
    total_counts: int
    next_token: NotRequired[str]
