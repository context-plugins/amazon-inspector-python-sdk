from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_security_scan_configuration_association_summary import (
    CodeSecurityScanConfigurationAssociationSummary,
    CodeSecurityScanConfigurationAssociationSummaryDict,
)


class ListCodeSecurityScanConfigurationAssociationsResponse(SdkBaseModel):
    associations: Optional[list[CodeSecurityScanConfigurationAssociationSummary]] = UNSET
    """A list of associations between code repositories and scan configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous
    request to continue listing results after the first page."""


class ListCodeSecurityScanConfigurationAssociationsResponseDict(TypedDict):
    associations: NotRequired[list[CodeSecurityScanConfigurationAssociationSummaryDict]]
    next_token: NotRequired[str]
