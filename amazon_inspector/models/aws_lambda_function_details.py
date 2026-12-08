from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_vpc_config import LambdaVpcConfig, LambdaVpcConfigDict


class AwsLambdaFunctionDetails(SdkBaseModel):
    function_name: str = Field(alias="functionName")
    """The name of the Amazon Web Services Lambda function."""

    runtime: str
    """The runtime environment for the Amazon Web Services Lambda function."""

    code_sha256: str = Field(alias="codeSha256")
    """The SHA256 hash of the Amazon Web Services Lambda function's deployment package."""

    version: str
    """The version of the Amazon Web Services Lambda function."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The Amazon Web Services Lambda function's execution role."""

    layers: Optional[list[str]] = UNSET
    """The Amazon Web Services Lambda function's layers. A Lambda function can have up to five layers."""

    vpc_config: Optional[LambdaVpcConfig] = Field(default=UNSET, alias="vpcConfig")
    package_type: Optional[str] = Field(default=UNSET, alias="packageType")
    """The type of deployment package. Set to Image for container image and set Zip for .zip file archive."""

    architectures: Optional[list[str]] = UNSET
    """The instruction set architecture that the Amazon Web Services Lambda function supports. Architecture is a string
    array with one of the valid values. The default architecture value is x86_64."""

    last_modified_at: Optional[str] = Field(default=UNSET, alias="lastModifiedAt")
    """The date and time that a user last updated the configuration, in ISO 8601 format"""


class AwsLambdaFunctionDetailsDict(TypedDict):
    function_name: str
    runtime: str
    code_sha256: str
    version: str
    execution_role_arn: str
    layers: NotRequired[list[str]]
    vpc_config: NotRequired[LambdaVpcConfigDict]
    package_type: NotRequired[str]
    architectures: NotRequired[list[str]]
    last_modified_at: NotRequired[str]
