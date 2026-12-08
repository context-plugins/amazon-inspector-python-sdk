from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectorscanconfigurationsListRequest(SdkBaseModel):
    aws_config_connector_arns: Optional[list[str]] = Field(default=UNSET, alias="awsConfigConnectorArns")
    """The list of Amazon Web Services Config connector ARNs to filter results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call. Valid range is 1 to 50. To retrieve the remaining
    results, make another request with the nextToken value returned from this request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results. Set this value to null for the first request. For subsequent calls, use
    the nextToken value returned from the previous request."""


class ConnectorscanconfigurationsListRequestDict(TypedDict):
    aws_config_connector_arns: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
