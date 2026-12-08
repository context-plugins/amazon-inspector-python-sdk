from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_scan_configuration_item import ConnectorScanConfigurationItem, ConnectorScanConfigurationItemDict


class ListConnectorScanConfigurationsResponse(SdkBaseModel):
    scan_configurations: list[ConnectorScanConfigurationItem] = Field(alias="scanConfigurations")
    """A list of scan configuration items."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token. If this value is not null, there are additional results available. Use this token in the
    nextToken parameter of a subsequent request to retrieve the next page of results."""


class ListConnectorScanConfigurationsResponseDict(TypedDict):
    scan_configurations: list[ConnectorScanConfigurationItemDict]
    next_token: NotRequired[str]
