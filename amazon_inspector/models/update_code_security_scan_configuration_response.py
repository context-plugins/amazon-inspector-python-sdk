from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateCodeSecurityScanConfigurationResponse(SdkBaseModel):
    scan_configuration_arn: Optional[str] = Field(default=UNSET, alias="scanConfigurationArn")
    """The Amazon Resource Name (ARN) of the updated scan configuration."""


class UpdateCodeSecurityScanConfigurationResponseDict(TypedDict):
    scan_configuration_arn: NotRequired[str]
