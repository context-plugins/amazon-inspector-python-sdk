from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .azure_scope_configuration_input import AzureScopeConfigurationInput, AzureScopeConfigurationInputDict


class AzureProviderDetailUpdate(SdkBaseModel):
    azure_regions: Optional[list[str]] = Field(default=UNSET, alias="azureRegions")
    """The updated Azure regions to scan."""

    scope_configuration: Optional[AzureScopeConfigurationInput] = Field(default=UNSET, alias="scopeConfiguration")
    auto_install_vm_scanner: Optional[bool] = Field(default=UNSET, alias="autoInstallVMScanner")
    """Specifies whether to automatically install the VM scanner on connected Azure resources."""


class AzureProviderDetailUpdateDict(TypedDict):
    azure_regions: NotRequired[list[str]]
    scope_configuration: NotRequired[AzureScopeConfigurationInputDict]
    auto_install_vm_scanner: NotRequired[bool]
