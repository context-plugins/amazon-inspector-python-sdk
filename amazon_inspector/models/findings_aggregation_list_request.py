from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_request import AggregationRequest, AggregationRequestDict
from .string_filter import StringFilter, StringFilterDict


class FindingsAggregationListRequest(SdkBaseModel):
    aggregation_type: str = Field(alias="aggregationType")
    """The type of the aggregation request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. If your response returns more than the maxResults maximum value it will also
    return a nextToken value. For subsequent calls, use the nextToken value returned from the previous request to
    continue listing results after the first page."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results the response can return. If your request would return more than the maximum the
    response will return a nextToken value, use this value when you call the action again to get the remaining
    results."""

    account_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="accountIds")
    """The Amazon Web Services account IDs to retrieve finding aggregation data for."""

    aggregation_request: Optional[AggregationRequest] = Field(default=UNSET, alias="aggregationRequest")
    """Exactly one member is set."""


class FindingsAggregationListRequestDict(TypedDict):
    aggregation_type: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    account_ids: NotRequired[list[StringFilterDict]]
    aggregation_request: NotRequired[AggregationRequestDict]
