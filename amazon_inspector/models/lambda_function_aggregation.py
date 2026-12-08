from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .map_filter import MapFilter, MapFilterDict
from .string_filter import StringFilter, StringFilterDict


class LambdaFunctionAggregation(SdkBaseModel):
    resource_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="resourceIds")
    """The resource IDs to include in the aggregation results."""

    function_names: Optional[list[StringFilter]] = Field(default=UNSET, alias="functionNames")
    """The Amazon Web Services Lambda function names to include in the aggregation results."""

    runtimes: Optional[list[StringFilter]] = UNSET
    """Returns findings aggregated by Amazon Web Services Lambda function runtime environments."""

    function_tags: Optional[list[MapFilter]] = Field(default=UNSET, alias="functionTags")
    """The tags to include in the aggregation results."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """The order to use for sorting the results."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """The finding severity to use for sorting the results."""


class LambdaFunctionAggregationDict(TypedDict):
    resource_ids: NotRequired[list[StringFilterDict]]
    function_names: NotRequired[list[StringFilterDict]]
    runtimes: NotRequired[list[StringFilterDict]]
    function_tags: NotRequired[list[MapFilterDict]]
    sort_order: NotRequired[str]
    sort_by: NotRequired[str]
