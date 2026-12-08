from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .code_security_resource import CodeSecurityResource, CodeSecurityResourceDict


class AssociateConfigurationRequest(SdkBaseModel):
    scan_configuration_arn: str = Field(alias="scanConfigurationArn")
    """The Amazon Resource Name (ARN) of the scan configuration."""

    resource: CodeSecurityResource
    """Exactly one member is set."""


class AssociateConfigurationRequestDict(TypedDict):
    scan_configuration_arn: str
    resource: CodeSecurityResourceDict
