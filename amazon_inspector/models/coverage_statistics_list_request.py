from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coverage_filter_criteria import CoverageFilterCriteria, CoverageFilterCriteriaDict


class CoverageStatisticsListRequest(SdkBaseModel):
    filter_criteria: Optional[CoverageFilterCriteria] = Field(default=UNSET, alias="filterCriteria")
    group_by: Optional[str] = Field(default=UNSET, alias="groupBy")
    """The value to group the results by."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous
    request to continue listing results after the first page."""


class CoverageStatisticsListRequestDict(TypedDict):
    filter_criteria: NotRequired[CoverageFilterCriteriaDict]
    group_by: NotRequired[str]
    next_token: NotRequired[str]
