from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_security_resource import CodeSecurityResource, CodeSecurityResourceDict
from .enums.status_code import StatusCodeOrStr


class FailedAssociationResult(SdkBaseModel):
    scan_configuration_arn: Optional[str] = Field(default=UNSET, alias="scanConfigurationArn")
    """The Amazon Resource Name (ARN) of the scan configuration that failed to be associated or disassociated."""

    resource: Optional[CodeSecurityResource] = UNSET
    """Exactly one member is set."""

    status_code: Optional[StatusCodeOrStr] = Field(default=UNSET, alias="statusCode")
    """The status code indicating why the association or disassociation failed."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """A message explaining why the association or disassociation failed."""


class FailedAssociationResultDict(TypedDict):
    scan_configuration_arn: NotRequired[str]
    resource: NotRequired[CodeSecurityResourceDict]
    status_code: NotRequired[StatusCodeOrStr]
    status_message: NotRequired[str]
