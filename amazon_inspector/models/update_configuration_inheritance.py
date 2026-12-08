from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateConfigurationInheritance(SdkBaseModel):
    ec2_configuration: Optional[str] = Field(default=UNSET, alias="ec2Configuration")
    """The inheritance mode for Amazon EC2 scan configuration. Set to INHERIT_FROM_ADMIN to reset the member account's
    Amazon EC2 scan configuration to inherit from the delegated administrator. If omitted, the member account's existing
    Amazon EC2 scan configuration is not changed."""

    ecr_configuration: Optional[str] = Field(default=UNSET, alias="ecrConfiguration")
    """The inheritance mode for Amazon ECR scan configuration. Set to INHERIT_FROM_ADMIN to reset the member account's
    Amazon ECR scan configuration to inherit from the delegated administrator. If omitted, the member account's existing
    Amazon ECR scan configuration is not changed."""

    ami_configuration: Optional[str] = Field(default=UNSET, alias="amiConfiguration")


class UpdateConfigurationInheritanceDict(TypedDict):
    ec2_configuration: NotRequired[str]
    ecr_configuration: NotRequired[str]
    ami_configuration: NotRequired[str]
