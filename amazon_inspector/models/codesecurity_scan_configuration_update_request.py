from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .code_security_scan_configuration import CodeSecurityScanConfiguration, CodeSecurityScanConfigurationDict


class CodesecurityScanConfigurationUpdateRequest(SdkBaseModel):
    scan_configuration_arn: str = Field(alias="scanConfigurationArn")
    """The Amazon Resource Name (ARN) of the scan configuration to update."""

    configuration: CodeSecurityScanConfiguration


class CodesecurityScanConfigurationUpdateRequestDict(TypedDict):
    scan_configuration_arn: str
    configuration: CodeSecurityScanConfigurationDict
