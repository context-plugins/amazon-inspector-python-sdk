from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .connector_scan_configuration import ConnectorScanConfiguration, ConnectorScanConfigurationDict


class ConnectorScanConfigurationItem(SdkBaseModel):
    aws_config_connector_arn: str = Field(alias="awsConfigConnectorArn")
    """The ARN of the Amazon Web Services Config connector."""

    connector_arns: list[str] = Field(alias="connectorArns")
    """The list of connector ARNs associated with this Amazon Web Services Config connector."""

    scan_configuration: ConnectorScanConfiguration = Field(alias="scanConfiguration")


class ConnectorScanConfigurationItemDict(TypedDict):
    aws_config_connector_arn: str
    connector_arns: list[str]
    scan_configuration: ConnectorScanConfigurationDict
