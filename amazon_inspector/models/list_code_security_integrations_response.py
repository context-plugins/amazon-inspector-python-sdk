from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_security_integration_summary import CodeSecurityIntegrationSummary, CodeSecurityIntegrationSummaryDict


class ListCodeSecurityIntegrationsResponse(SdkBaseModel):
    integrations: Optional[list[CodeSecurityIntegrationSummary]] = UNSET
    """A list of code security integration summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request. For subsequent calls, use the NextToken value returned from the previous request to continue
    listing results after the first page."""


class ListCodeSecurityIntegrationsResponseDict(TypedDict):
    integrations: NotRequired[list[CodeSecurityIntegrationSummaryDict]]
    next_token: NotRequired[str]
