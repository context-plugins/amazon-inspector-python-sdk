from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_filter_criteria import ConnectorFilterCriteria, ConnectorFilterCriteriaDict


class ConnectorListRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another request
    with the nextToken value returned from this request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results. Set this value to null for the first request. For subsequent calls, use
    the nextToken value returned from the previous request."""

    filter_criteria: Optional[ConnectorFilterCriteria] = Field(default=UNSET, alias="filterCriteria")


class ConnectorListRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filter_criteria: NotRequired[ConnectorFilterCriteriaDict]
