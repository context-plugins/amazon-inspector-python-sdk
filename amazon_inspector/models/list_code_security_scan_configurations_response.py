from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_security_scan_configuration_summary import (
    CodeSecurityScanConfigurationSummary,
    CodeSecurityScanConfigurationSummaryDict,
)


class ListCodeSecurityScanConfigurationsResponse(SdkBaseModel):
    configurations: Optional[list[CodeSecurityScanConfigurationSummary]] = UNSET
    """A list of code security scan configuration summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request. For subsequent calls, use the NextToken value returned from the previous request to continue
    listing results after the first page."""


class ListCodeSecurityScanConfigurationsResponseDict(TypedDict):
    configurations: NotRequired[list[CodeSecurityScanConfigurationSummaryDict]]
    next_token: NotRequired[str]
