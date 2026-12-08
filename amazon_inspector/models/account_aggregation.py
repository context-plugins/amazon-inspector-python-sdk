from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountAggregation(SdkBaseModel):
    finding_type: Optional[str] = Field(default=UNSET, alias="findingType")
    """The type of finding."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The type of resource."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """The sort order (ascending or descending)."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """The value to sort by."""


class AccountAggregationDict(TypedDict):
    finding_type: NotRequired[str]
    resource_type: NotRequired[str]
    sort_order: NotRequired[str]
    sort_by: NotRequired[str]
