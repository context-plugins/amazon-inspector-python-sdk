from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .code_security_resource import CodeSecurityResource, CodeSecurityResourceDict


class DisassociateConfigurationRequest(SdkBaseModel):
    scan_configuration_arn: str = Field(alias="scanConfigurationArn")
    """The Amazon Resource Name (ARN) of the scan configuration to disassociate from a code repository."""

    resource: CodeSecurityResource
    """Exactly one member is set."""


class DisassociateConfigurationRequestDict(TypedDict):
    scan_configuration_arn: str
    resource: CodeSecurityResourceDict
