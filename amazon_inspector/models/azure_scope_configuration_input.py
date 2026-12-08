from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scope_configuration_input import ScopeConfigurationInput, ScopeConfigurationInputDict


class AzureScopeConfigurationInput(SdkBaseModel):
    vm_scanning: Optional[ScopeConfigurationInput] = Field(default=UNSET, alias="vmScanning")
    container_image_scanning: Optional[ScopeConfigurationInput] = Field(default=UNSET, alias="containerImageScanning")
    serverless_scanning: Optional[ScopeConfigurationInput] = Field(default=UNSET, alias="serverlessScanning")


class AzureScopeConfigurationInputDict(TypedDict):
    vm_scanning: NotRequired[ScopeConfigurationInputDict]
    container_image_scanning: NotRequired[ScopeConfigurationInputDict]
    serverless_scanning: NotRequired[ScopeConfigurationInputDict]
