from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteCisScanConfigurationResponse(SdkBaseModel):
    scan_configuration_arn: str = Field(alias="scanConfigurationArn")
    """The ARN of the CIS scan configuration."""


class DeleteCisScanConfigurationResponseDict(TypedDict):
    scan_configuration_arn: str
