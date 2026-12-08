from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_target_resource_aggregation import CisTargetResourceAggregation, CisTargetResourceAggregationDict


class ListCisScanResultsAggregatedByTargetResourceResponse(SdkBaseModel):
    target_resource_aggregations: Optional[list[CisTargetResourceAggregation]] = Field(
        default=UNSET, alias="targetResourceAggregations"
    )
    """The resource aggregations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from a previous request that's used to retrieve the next page of results."""


class ListCisScanResultsAggregatedByTargetResourceResponseDict(TypedDict):
    target_resource_aggregations: NotRequired[list[CisTargetResourceAggregationDict]]
    next_token: NotRequired[str]
