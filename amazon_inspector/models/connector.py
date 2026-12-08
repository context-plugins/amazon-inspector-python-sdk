from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .azure_scope_configuration import AzureScopeConfiguration, AzureScopeConfigurationDict
from .connector_health import ConnectorHealth, ConnectorHealthDict
from .enums.enablement_status import EnablementStatusOrStr


class Connector(SdkBaseModel):
    connector_arn: str = Field(alias="connectorArn")
    """The Amazon Resource Name (ARN) of the connector."""

    name: Optional[str] = UNSET
    """The name of the connector."""

    description: Optional[str] = UNSET
    """A description of the connector."""

    provider: Literal["AZURE"] = "AZURE"
    """The cloud provider for the connector."""

    enablement_status: Optional[EnablementStatusOrStr] = Field(default=UNSET, alias="enablementStatus")
    """The enablement status of the connector, which indicates whether the connector is active and scanning
    resources."""

    enablement_status_reason: Optional[str] = Field(default=UNSET, alias="enablementStatusReason")
    """Additional information about the current enablement status of the connector."""

    health: Optional[ConnectorHealth] = UNSET
    created_at: str = Field(alias="createdAt")
    """The date and time when the connector was created."""

    updated_at: str = Field(alias="updatedAt")
    """The date and time when the connector was last updated."""

    azure_regions: Optional[list[str]] = Field(default=UNSET, alias="azureRegions")
    """The Azure regions configured for the connector."""

    aws_config_connector_arn: Optional[str] = Field(default=UNSET, alias="awsConfigConnectorArn")
    """The ARN of the Amazon Web Services Config connector associated with this connector."""

    scope_configuration: Optional[AzureScopeConfiguration] = Field(default=UNSET, alias="scopeConfiguration")
    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the connector."""

    auto_install_vm_scanner: Optional[bool] = Field(default=UNSET, alias="autoInstallVMScanner")
    """Specifies whether the VM scanner is automatically installed on connected resources."""


class ConnectorDict(TypedDict):
    connector_arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    provider: Literal["AZURE"]
    enablement_status: NotRequired[EnablementStatusOrStr]
    enablement_status_reason: NotRequired[str]
    health: NotRequired[ConnectorHealthDict]
    created_at: str
    updated_at: str
    azure_regions: NotRequired[list[str]]
    aws_config_connector_arn: NotRequired[str]
    scope_configuration: NotRequired[AzureScopeConfigurationDict]
    tags: NotRequired[dict[str, str]]
    auto_install_vm_scanner: NotRequired[bool]
