from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LambdaVpcConfig(SdkBaseModel):
    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """A list of VPC subnet IDs."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The VPC security groups and subnets that are attached to an Amazon Web Services Lambda function. For more
    information, see VPC Settings."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="vpcId")
    """The ID of the VPC."""


class LambdaVpcConfigDict(TypedDict):
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
    vpc_id: NotRequired[str]
