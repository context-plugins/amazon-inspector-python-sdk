from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FindingTypeAggregation(SdkBaseModel):
    finding_type: Optional[str] = Field(default=UNSET, alias="findingType")
    """The finding type to aggregate."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The resource type to aggregate."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """The order to sort results by."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """The value to sort results by."""


class FindingTypeAggregationDict(TypedDict):
    finding_type: NotRequired[str]
    resource_type: NotRequired[str]
    sort_order: NotRequired[str]
    sort_by: NotRequired[str]
