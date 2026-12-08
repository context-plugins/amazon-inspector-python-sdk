from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AwsEc2InstanceDetails(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the Amazon EC2 instance."""

    image_id: Optional[str] = Field(default=UNSET, alias="imageId")
    """The image ID of the Amazon EC2 instance."""

    ip_v4_addresses: Optional[list[str]] = Field(default=UNSET, alias="ipV4Addresses")
    """The IPv4 addresses of the Amazon EC2 instance."""

    ip_v6_addresses: Optional[list[str]] = Field(default=UNSET, alias="ipV6Addresses")
    """The IPv6 addresses of the Amazon EC2 instance."""

    key_name: Optional[str] = Field(default=UNSET, alias="keyName")
    """The name of the key pair used to launch the Amazon EC2 instance."""

    iam_instance_profile_arn: Optional[str] = Field(default=UNSET, alias="iamInstanceProfileArn")
    """The IAM instance profile ARN of the Amazon EC2 instance."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="vpcId")
    """The VPC ID of the Amazon EC2 instance."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="subnetId")
    """The subnet ID of the Amazon EC2 instance."""

    launched_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="launchedAt")
    """The date and time the Amazon EC2 instance was launched at."""

    platform: Optional[str] = UNSET
    """The platform of the Amazon EC2 instance."""


class AwsEc2InstanceDetailsDict(TypedDict):
    type_: NotRequired[str]
    image_id: NotRequired[str]
    ip_v4_addresses: NotRequired[list[str]]
    ip_v6_addresses: NotRequired[list[str]]
    key_name: NotRequired[str]
    iam_instance_profile_arn: NotRequired[str]
    vpc_id: NotRequired[str]
    subnet_id: NotRequired[str]
    launched_at: NotRequired[RFC3339DateTime]
    platform: NotRequired[str]
