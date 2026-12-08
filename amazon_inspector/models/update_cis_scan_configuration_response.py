from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateCisScanConfigurationResponse(SdkBaseModel):
    scan_configuration_arn: str = Field(alias="scanConfigurationArn")
    """The CIS scan configuration ARN."""


class UpdateCisScanConfigurationResponseDict(TypedDict):
    scan_configuration_arn: str
