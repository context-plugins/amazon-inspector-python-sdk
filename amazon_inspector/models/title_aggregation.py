from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .string_filter import StringFilter, StringFilterDict


class TitleAggregation(SdkBaseModel):
    titles: Optional[list[StringFilter]] = UNSET
    """The finding titles to aggregate on."""

    vulnerability_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="vulnerabilityIds")
    """The vulnerability IDs of the findings."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The resource type to aggregate on."""

    finding_type: Optional[str] = Field(default=UNSET, alias="findingType")
    """The type of finding to aggregate on."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """The order to sort results by."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """The value to sort results by."""


class TitleAggregationDict(TypedDict):
    titles: NotRequired[list[StringFilterDict]]
    vulnerability_ids: NotRequired[list[StringFilterDict]]
    resource_type: NotRequired[str]
    finding_type: NotRequired[str]
    sort_order: NotRequired[str]
    sort_by: NotRequired[str]
