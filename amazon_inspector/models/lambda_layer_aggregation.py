from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .string_filter import StringFilter, StringFilterDict


class LambdaLayerAggregation(SdkBaseModel):
    function_names: Optional[list[StringFilter]] = Field(default=UNSET, alias="functionNames")
    """The names of the Amazon Web Services Lambda functions associated with the layers."""

    resource_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="resourceIds")
    """The resource IDs for the Amazon Web Services Lambda function layers."""

    layer_arns: Optional[list[StringFilter]] = Field(default=UNSET, alias="layerArns")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Lambda function layer."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """The order to use for sorting the results."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """The finding severity to use for sorting the results."""


class LambdaLayerAggregationDict(TypedDict):
    function_names: NotRequired[list[StringFilterDict]]
    resource_ids: NotRequired[list[StringFilterDict]]
    layer_arns: NotRequired[list[StringFilterDict]]
    sort_order: NotRequired[str]
    sort_by: NotRequired[str]
