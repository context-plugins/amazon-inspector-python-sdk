from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceStatus(SdkBaseModel):
    ec2: str
    """The status of Amazon Inspector scanning for Amazon EC2 resources."""

    ecr: str
    """The status of Amazon Inspector scanning for Amazon ECR resources."""

    lambda_: Optional[str] = Field(default=UNSET, alias="lambda")
    """The status of Amazon Inspector scanning for Amazon Web Services Lambda function."""

    lambda_code: Optional[str] = Field(default=UNSET, alias="lambdaCode")
    """The status of Amazon Inspector scanning for custom application code for Amazon Web Services Lambda functions."""

    code_repository: Optional[str] = Field(default=UNSET, alias="codeRepository")
    """The status of Amazon Inspector scanning for code repositories."""

    ami: Optional[str] = UNSET
    """The status of Amazon Machine Image (AMI) scanning for the account."""


class ResourceStatusDict(TypedDict):
    ec2: str
    ecr: str
    lambda_: NotRequired[str]
    lambda_code: NotRequired[str]
    code_repository: NotRequired[str]
    ami: NotRequired[str]
