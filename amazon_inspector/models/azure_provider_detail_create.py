from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .azure_scope_configuration_input import AzureScopeConfigurationInput, AzureScopeConfigurationInputDict


class AzureProviderDetailCreate(SdkBaseModel):
    aws_config_connector_arn: str = Field(alias="awsConfigConnectorArn")
    """The ARN of the Amazon Web Services Config connector to associate with this connector."""

    scope_configuration: AzureScopeConfigurationInput = Field(alias="scopeConfiguration")
    azure_regions: list[str] = Field(alias="azureRegions")
    """The Azure regions to scan."""

    auto_install_vm_scanner: Optional[bool] = Field(default=UNSET, alias="autoInstallVMScanner")
    """Specifies whether to automatically install the VM scanner on connected Azure resources. Defaults to true."""


class AzureProviderDetailCreateDict(TypedDict):
    aws_config_connector_arn: str
    scope_configuration: AzureScopeConfigurationInputDict
    azure_regions: list[str]
    auto_install_vm_scanner: NotRequired[bool]
