from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .private_ip import PrivateIp, PrivateIpDict
from .security_group import SecurityGroup, SecurityGroupDict


class NetworkInterface(SdkBaseModel):
    network_interface_id: Optional[str] = Field(default=UNSET, alias="networkInterfaceId")
    """The ID of the network interface."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="subnetId")
    """The ID of a subnet associated with the network interface."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="vpcId")
    """The ID of a VPC associated with the network interface."""

    private_dns_name: Optional[str] = Field(default=UNSET, alias="privateDnsName")
    """The name of a private DNS associated with the network interface."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="privateIpAddress")
    """The private IP address associated with the network interface."""

    private_ip_addresses: Optional[list[PrivateIp]] = Field(default=UNSET, alias="privateIpAddresses")
    """A list of the private IP addresses associated with the network interface. Includes the privateDnsName and
    privateIpAddress."""

    public_dns_name: Optional[str] = Field(default=UNSET, alias="publicDnsName")
    """The name of a public DNS associated with the network interface."""

    public_ip: Optional[str] = Field(default=UNSET, alias="publicIp")
    """The public IP address from which the network interface is reachable."""

    ipv6_addresses: Optional[list[str]] = Field(default=UNSET, alias="ipv6Addresses")
    """The IP addresses associated with the network interface."""

    security_groups: Optional[list[SecurityGroup]] = Field(default=UNSET, alias="securityGroups")
    """A list of the security groups associated with the network interface. Includes the groupId and groupName."""


class NetworkInterfaceDict(TypedDict):
    network_interface_id: NotRequired[str]
    subnet_id: NotRequired[str]
    vpc_id: NotRequired[str]
    private_dns_name: NotRequired[str]
    private_ip_address: NotRequired[str]
    private_ip_addresses: NotRequired[list[PrivateIpDict]]
    public_dns_name: NotRequired[str]
    public_ip: NotRequired[str]
    ipv6_addresses: NotRequired[list[str]]
    security_groups: NotRequired[list[SecurityGroupDict]]
