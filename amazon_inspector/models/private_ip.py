from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrivateIp(SdkBaseModel):
    private_dns_name: Optional[str] = Field(default=UNSET, alias="privateDnsName")
    """The DNS name of the private IP address."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="privateIpAddress")
    """The full IP address of the network inteface."""


class PrivateIpDict(TypedDict):
    private_dns_name: NotRequired[str]
    private_ip_address: NotRequired[str]
