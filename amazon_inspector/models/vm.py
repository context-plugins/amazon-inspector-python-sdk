from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Vm(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the VM instance."""

    vm_name: Optional[str] = Field(default=UNSET, alias="vmName")
    """The name of the VM instance."""

    vm_image_reference: Optional[str] = Field(default=UNSET, alias="vmImageReference")
    """The image reference of the VM instance."""

    ip_v4_addresses: Optional[list[str]] = Field(default=UNSET, alias="ipV4Addresses")
    """The IPv4 addresses of the VM instance."""

    ip_v6_addresses: Optional[list[str]] = Field(default=UNSET, alias="ipV6Addresses")
    """The IPv6 addresses of the VM instance."""

    network_id: Optional[str] = Field(default=UNSET, alias="networkId")
    """The network ID associated with the VM instance."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The subnet IDs of the VM instance."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The security group IDs associated with the VM instance."""

    launched_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="launchedAt")
    """The date and time the VM instance was launched."""

    platform: Optional[str] = UNSET
    """The platform of the VM instance."""

    execution_role: Optional[str] = Field(default=UNSET, alias="executionRole")
    """The execution role of the VM instance."""

    key_name: Optional[str] = Field(default=UNSET, alias="keyName")
    """The key name associated with the VM instance."""


class VmDict(TypedDict):
    type_: NotRequired[str]
    vm_name: NotRequired[str]
    vm_image_reference: NotRequired[str]
    ip_v4_addresses: NotRequired[list[str]]
    ip_v6_addresses: NotRequired[list[str]]
    network_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
    launched_at: NotRequired[RFC3339DateTime]
    platform: NotRequired[str]
    execution_role: NotRequired[str]
    key_name: NotRequired[str]
