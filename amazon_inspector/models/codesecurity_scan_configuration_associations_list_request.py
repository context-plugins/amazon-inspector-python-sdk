from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CodesecurityScanConfigurationAssociationsListRequest(SdkBaseModel):
    scan_configuration_arn: str = Field(alias="scanConfigurationArn")
    """The Amazon Resource Name (ARN) of the scan configuration to list associations for."""


class CodesecurityScanConfigurationAssociationsListRequestDict(TypedDict):
    scan_configuration_arn: str
