from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ComputePlatform(SdkBaseModel):
    vendor: Optional[str] = UNSET
    """The compute platform vendor."""

    product: Optional[str] = UNSET
    """The compute platform product."""

    version: Optional[str] = UNSET
    """The compute platform version."""


class ComputePlatformDict(TypedDict):
    vendor: NotRequired[str]
    product: NotRequired[str]
    version: NotRequired[str]
