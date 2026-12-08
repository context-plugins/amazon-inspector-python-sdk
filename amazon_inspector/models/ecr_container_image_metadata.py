from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class EcrContainerImageMetadata(SdkBaseModel):
    tags: Optional[list[str]] = UNSET
    """Tags associated with the Amazon ECR image metadata."""

    image_pulled_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="imagePulledAt")
    """The date an image was last pulled at."""

    last_in_use_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastInUseAt")
    """The last time an Amazon ECR image was used in an Amazon ECS task or Amazon EKS pod."""

    in_use_count: Optional[int] = Field(default=UNSET, alias="inUseCount")
    """The number of Amazon ECS tasks or Amazon EKS pods where the Amazon ECR container image is in use."""


class EcrContainerImageMetadataDict(TypedDict):
    tags: NotRequired[list[str]]
    image_pulled_at: NotRequired[RFC3339DateTime]
    last_in_use_at: NotRequired[RFC3339DateTime]
    in_use_count: NotRequired[int]
