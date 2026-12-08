from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCisScanConfigurationResponse(SdkBaseModel):
    scan_configuration_arn: Optional[str] = Field(default=UNSET, alias="scanConfigurationArn")
    """The scan configuration ARN for the CIS scan configuration."""


class CreateCisScanConfigurationResponseDict(TypedDict):
    scan_configuration_arn: NotRequired[str]
