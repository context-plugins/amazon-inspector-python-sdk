from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MachineImageMetadata(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the machine image."""

    platform: Optional[str] = UNSET
    """The platform of the machine image."""


class MachineImageMetadataDict(TypedDict):
    tags: NotRequired[dict[str, str]]
    platform: NotRequired[str]
