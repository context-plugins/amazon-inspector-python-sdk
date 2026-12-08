from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .map_filter import MapFilter, MapFilterDict
from .string_filter import StringFilter, StringFilterDict


class Ec2InstanceAggregation(SdkBaseModel):
    amis: Optional[list[StringFilter]] = UNSET
    """The AMI IDs associated with the Amazon EC2 instances to aggregate findings for."""

    operating_systems: Optional[list[StringFilter]] = Field(default=UNSET, alias="operatingSystems")
    """The operating system types to aggregate findings for. Valid values must be uppercase and underscore separated,
    examples are ORACLE_LINUX_7 and ALPINE_LINUX_3_8."""

    instance_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="instanceIds")
    """The Amazon EC2 instance IDs to aggregate findings for."""

    instance_tags: Optional[list[MapFilter]] = Field(default=UNSET, alias="instanceTags")
    """The Amazon EC2 instance tags to aggregate findings for."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """The order to sort results by."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """The value to sort results by."""


class Ec2InstanceAggregationDict(TypedDict):
    amis: NotRequired[list[StringFilterDict]]
    operating_systems: NotRequired[list[StringFilterDict]]
    instance_ids: NotRequired[list[StringFilterDict]]
    instance_tags: NotRequired[list[MapFilterDict]]
    sort_order: NotRequired[str]
    sort_by: NotRequired[str]
