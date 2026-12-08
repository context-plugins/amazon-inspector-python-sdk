from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CodesecurityScanConfigurationGetRequest(SdkBaseModel):
    scan_configuration_arn: str = Field(alias="scanConfigurationArn")
    """The Amazon Resource Name (ARN) of the scan configuration to retrieve."""


class CodesecurityScanConfigurationGetRequestDict(TypedDict):
    scan_configuration_arn: str
