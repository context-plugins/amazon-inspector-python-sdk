from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .string_filter import StringFilter, StringFilterDict


class AmiAggregation(SdkBaseModel):
    amis: Optional[list[StringFilter]] = UNSET
    """The IDs of AMIs to aggregate findings for."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """The order to sort results by."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """The value to sort results by."""

    scan_sources: Optional[list[str]] = Field(default=UNSET, alias="scanSources")
    """The scan sources to filter the aggregation results by."""


class AmiAggregationDict(TypedDict):
    amis: NotRequired[list[StringFilterDict]]
    sort_order: NotRequired[str]
    sort_by: NotRequired[str]
    scan_sources: NotRequired[list[str]]
