from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_response import AggregationResponse, AggregationResponseDict


class ListFindingAggregationsResponse(SdkBaseModel):
    aggregation_type: str = Field(alias="aggregationType")
    """The type of aggregation to perform."""

    responses: Optional[list[AggregationResponse]] = UNSET
    """Objects that contain the results of an aggregation operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous
    request to continue listing results after the first page."""


class ListFindingAggregationsResponseDict(TypedDict):
    aggregation_type: str
    responses: NotRequired[list[AggregationResponseDict]]
    next_token: NotRequired[str]
