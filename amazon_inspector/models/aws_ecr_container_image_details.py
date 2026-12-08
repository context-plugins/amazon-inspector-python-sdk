from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AwsEcrContainerImageDetails(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository the Amazon ECR container image resides in."""

    image_tags: Optional[list[str]] = Field(default=UNSET, alias="imageTags")
    """The image tags attached to the Amazon ECR container image."""

    pushed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="pushedAt")
    """The date and time the Amazon ECR container image was pushed."""

    author: Optional[str] = UNSET
    """The image author of the Amazon ECR container image."""

    architecture: Optional[str] = UNSET
    """The architecture of the Amazon ECR container image."""

    image_hash: str = Field(alias="imageHash")
    """The image hash of the Amazon ECR container image."""

    registry: str
    """The registry for the Amazon ECR container image."""

    platform: Optional[str] = UNSET
    """The platform of the Amazon ECR container image."""

    last_in_use_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastInUseAt")
    """The last time an Amazon ECR image was used in an Amazon ECS task or Amazon EKS pod."""

    in_use_count: Optional[int] = Field(default=UNSET, alias="inUseCount")
    """The number of Amazon ECS tasks or Amazon EKS pods where the Amazon ECR container image is in use."""


class AwsEcrContainerImageDetailsDict(TypedDict):
    repository_name: str
    image_tags: NotRequired[list[str]]
    pushed_at: NotRequired[RFC3339DateTime]
    author: NotRequired[str]
    architecture: NotRequired[str]
    image_hash: str
    registry: str
    platform: NotRequired[str]
    last_in_use_at: NotRequired[RFC3339DateTime]
    in_use_count: NotRequired[int]
