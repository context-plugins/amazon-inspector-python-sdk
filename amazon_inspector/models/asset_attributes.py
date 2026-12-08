from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_interface import NetworkInterface, NetworkInterfaceDict
from .tag_model import TagModel, TagModelDict


class AssetAttributes(SdkBaseModel):
    schema_version: int = Field(alias="schemaVersion")
    """The schema version of this data type."""

    agent_id: Optional[str] = Field(default=UNSET, alias="agentId")
    """The ID of the agent that is installed on the EC2 instance where the finding is generated."""

    auto_scaling_group: Optional[str] = Field(default=UNSET, alias="autoScalingGroup")
    """The Auto Scaling group of the EC2 instance where the finding is generated."""

    ami_id: Optional[str] = Field(default=UNSET, alias="amiId")
    """The ID of the Amazon Machine Image (AMI) that is installed on the EC2 instance where the finding is generated."""

    hostname: Optional[str] = UNSET
    """The hostname of the EC2 instance where the finding is generated."""

    ipv4_addresses: Optional[list[str]] = Field(default=UNSET, alias="ipv4Addresses")
    """The list of IP v4 addresses of the EC2 instance where the finding is generated."""

    tags: Optional[list[TagModel]] = UNSET
    """The tags related to the EC2 instance where the finding is generated."""

    network_interfaces: Optional[list[NetworkInterface]] = Field(default=UNSET, alias="networkInterfaces")
    """An array of the network interfaces interacting with the EC2 instance where the finding is generated."""


class AssetAttributesDict(TypedDict):
    schema_version: int
    agent_id: NotRequired[str]
    auto_scaling_group: NotRequired[str]
    ami_id: NotRequired[str]
    hostname: NotRequired[str]
    ipv4_addresses: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    network_interfaces: NotRequired[list[NetworkInterfaceDict]]
