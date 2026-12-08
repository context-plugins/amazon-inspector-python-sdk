from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_criteria import FilterCriteria, FilterCriteriaDict
from .sort_criteria import SortCriteria, SortCriteriaDict


class FindingsListRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results the response can return. If your request would return more than the maximum the
    response will return a nextToken value, use this value when you call the action again to get the remaining
    results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. If your response returns more than the maxResults maximum value it will also
    return a nextToken value. For subsequent calls, use the nextToken value returned from the previous request to
    continue listing results after the first page."""

    filter_criteria: Optional[FilterCriteria] = Field(default=UNSET, alias="filterCriteria")
    sort_criteria: Optional[SortCriteria] = Field(default=UNSET, alias="sortCriteria")


class FindingsListRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filter_criteria: NotRequired[FilterCriteriaDict]
    sort_criteria: NotRequired[SortCriteriaDict]
