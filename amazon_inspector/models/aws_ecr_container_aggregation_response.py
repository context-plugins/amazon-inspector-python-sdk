from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class AwsEcrContainerAggregationResponse(SdkBaseModel):
    resource_id: str = Field(alias="resourceId")
    """The resource ID of the container."""

    image_sha: Optional[str] = Field(default=UNSET, alias="imageSha")
    """The SHA value of the container image."""

    repository: Optional[str] = UNSET
    """The container repository."""

    architecture: Optional[str] = UNSET
    """The architecture of the container."""

    image_tags: Optional[list[str]] = Field(default=UNSET, alias="imageTags")
    """The container image stags."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID of the account that owns the container."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")
    last_in_use_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastInUseAt")
    """The last time an Amazon ECR image was used in an Amazon ECS task or Amazon EKS pod."""

    in_use_count: Optional[int] = Field(default=UNSET, alias="inUseCount")
    """The number of Amazon ECS tasks or Amazon EKS pods where the Amazon ECR container image is in use."""


class AwsEcrContainerAggregationResponseDict(TypedDict):
    resource_id: str
    image_sha: NotRequired[str]
    repository: NotRequired[str]
    architecture: NotRequired[str]
    image_tags: NotRequired[list[str]]
    account_id: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
    last_in_use_at: NotRequired[RFC3339DateTime]
    in_use_count: NotRequired[int]
