from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .network_path import NetworkPath, NetworkPathDict
from .port_range import PortRange, PortRangeDict


class NetworkReachabilityDetails(SdkBaseModel):
    open_port_range: PortRange = Field(alias="openPortRange")
    protocol: str
    """The protocol associated with a finding."""

    network_path: NetworkPath = Field(alias="networkPath")


class NetworkReachabilityDetailsDict(TypedDict):
    open_port_range: PortRangeDict
    protocol: str
    network_path: NetworkPathDict
