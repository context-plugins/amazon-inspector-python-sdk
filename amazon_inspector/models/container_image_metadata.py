from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ContainerImageMetadata(SdkBaseModel):
    image_tags: Optional[list[str]] = Field(default=UNSET, alias="imageTags")
    """The tags attached to the container image."""

    image_pulled_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="imagePulledAt")
    """The date and time the container image was pulled."""

    last_in_use_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastInUseAt")
    """The last time the container image was in use."""

    in_use_count: Optional[int] = Field(default=UNSET, alias="inUseCount")
    """The number of times the container image is in use."""


class ContainerImageMetadataDict(TypedDict):
    image_tags: NotRequired[list[str]]
    image_pulled_at: NotRequired[RFC3339DateTime]
    last_in_use_at: NotRequired[RFC3339DateTime]
    in_use_count: NotRequired[int]
