from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Image(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository the container image resides in."""

    registry: Optional[str] = UNSET
    """The registry for the container image."""

    image_tags: Optional[list[str]] = Field(default=UNSET, alias="imageTags")
    """The image tags attached to the container image."""

    image_digest: Optional[str] = Field(default=UNSET, alias="imageDigest")
    """The image digest of the container image."""

    pushed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="pushedAt")
    """The date and time the container image was pushed."""

    architecture: Optional[str] = UNSET
    """The architecture of the container image."""

    author: Optional[str] = UNSET
    """The author of the container image."""

    in_use_count: Optional[int] = Field(default=UNSET, alias="inUseCount")
    """The number of times the container image is in use."""

    last_in_use_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastInUseAt")
    """The last time the container image was in use."""

    platform: Optional[str] = UNSET
    """The platform of the container image."""


class ImageDict(TypedDict):
    repository_name: NotRequired[str]
    registry: NotRequired[str]
    image_tags: NotRequired[list[str]]
    image_digest: NotRequired[str]
    pushed_at: NotRequired[RFC3339DateTime]
    architecture: NotRequired[str]
    author: NotRequired[str]
    in_use_count: NotRequired[int]
    last_in_use_at: NotRequired[RFC3339DateTime]
    platform: NotRequired[str]
