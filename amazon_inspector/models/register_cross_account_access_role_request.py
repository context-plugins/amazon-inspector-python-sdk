from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RegisterCrossAccountAccessRoleRequest(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that grants Amazon Inspector access to AWS Services needed to perform security
    assessments."""


class RegisterCrossAccountAccessRoleRequestDict(TypedDict):
    role_arn: str
