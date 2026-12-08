from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_filter import DateFilter, DateFilterDict
from .number_filter import NumberFilter, NumberFilterDict
from .string_filter import StringFilter, StringFilterDict


class AwsEcrContainerAggregation(SdkBaseModel):
    resource_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="resourceIds")
    """The container resource IDs."""

    image_shas: Optional[list[StringFilter]] = Field(default=UNSET, alias="imageShas")
    """The image SHA values."""

    repositories: Optional[list[StringFilter]] = UNSET
    """The container repositories."""

    architectures: Optional[list[StringFilter]] = UNSET
    """The architecture of the containers."""

    image_tags: Optional[list[StringFilter]] = Field(default=UNSET, alias="imageTags")
    """The image tags."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """The sort order (ascending or descending)."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """The value to sort by."""

    last_in_use_at: Optional[list[DateFilter]] = Field(default=UNSET, alias="lastInUseAt")
    """The last time an Amazon ECR image was used in an Amazon ECS task or Amazon EKS pod."""

    in_use_count: Optional[list[NumberFilter]] = Field(default=UNSET, alias="inUseCount")
    """The number of Amazon ECS tasks or Amazon EKS pods where the Amazon ECR container image is in use."""


class AwsEcrContainerAggregationDict(TypedDict):
    resource_ids: NotRequired[list[StringFilterDict]]
    image_shas: NotRequired[list[StringFilterDict]]
    repositories: NotRequired[list[StringFilterDict]]
    architectures: NotRequired[list[StringFilterDict]]
    image_tags: NotRequired[list[StringFilterDict]]
    sort_order: NotRequired[str]
    sort_by: NotRequired[str]
    last_in_use_at: NotRequired[list[DateFilterDict]]
    in_use_count: NotRequired[list[NumberFilterDict]]
