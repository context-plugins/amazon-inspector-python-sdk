from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class DescribeCrossAccountAccessRoleResponse(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The ARN that specifies the IAM role that Amazon Inspector uses to access your AWS account."""

    valid: bool
    """A Boolean value that specifies whether the IAM role has the necessary policies attached to enable Amazon
    Inspector to access your AWS account."""

    registered_at: RFC3339DateTime = Field(alias="registeredAt")
    """The date when the cross-account access role was registered."""


class DescribeCrossAccountAccessRoleResponseDict(TypedDict):
    role_arn: str
    valid: bool
    registered_at: RFC3339DateTime
