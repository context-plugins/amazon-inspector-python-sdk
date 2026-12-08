from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PortRange(SdkBaseModel):
    begin: int
    """The beginning port in a port range."""

    end: int
    """The ending port in a port range."""


class PortRangeDict(TypedDict):
    begin: int
    end: int
