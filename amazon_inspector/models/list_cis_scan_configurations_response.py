from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_scan_configuration import CisScanConfiguration, CisScanConfigurationDict


class ListCisScanConfigurationsResponse(SdkBaseModel):
    scan_configurations: Optional[list[CisScanConfiguration]] = Field(default=UNSET, alias="scanConfigurations")
    """The CIS scan configuration scan configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from a previous request that's used to retrieve the next page of results."""


class ListCisScanConfigurationsResponseDict(TypedDict):
    scan_configurations: NotRequired[list[CisScanConfigurationDict]]
    next_token: NotRequired[str]
