from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scope_configuration import ScopeConfiguration, ScopeConfigurationDict


class AzureScopeConfiguration(SdkBaseModel):
    vm_scanning: Optional[ScopeConfiguration] = Field(default=UNSET, alias="vmScanning")
    container_image_scanning: Optional[ScopeConfiguration] = Field(default=UNSET, alias="containerImageScanning")
    serverless_scanning: Optional[ScopeConfiguration] = Field(default=UNSET, alias="serverlessScanning")


class AzureScopeConfigurationDict(TypedDict):
    vm_scanning: NotRequired[ScopeConfigurationDict]
    container_image_scanning: NotRequired[ScopeConfigurationDict]
    serverless_scanning: NotRequired[ScopeConfigurationDict]
