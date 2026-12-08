from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_security_resource import CodeSecurityResource, CodeSecurityResourceDict


class SuccessfulAssociationResult(SdkBaseModel):
    scan_configuration_arn: Optional[str] = Field(default=UNSET, alias="scanConfigurationArn")
    """The Amazon Resource Name (ARN) of the scan configuration that was successfully associated or disassociated."""

    resource: Optional[CodeSecurityResource] = UNSET
    """Exactly one member is set."""


class SuccessfulAssociationResultDict(TypedDict):
    scan_configuration_arn: NotRequired[str]
    resource: NotRequired[CodeSecurityResourceDict]
