from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_check_aggregation import CisCheckAggregation, CisCheckAggregationDict


class ListCisScanResultsAggregatedByChecksResponse(SdkBaseModel):
    check_aggregations: Optional[list[CisCheckAggregation]] = Field(default=UNSET, alias="checkAggregations")
    """The check aggregations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from a previous request that's used to retrieve the next page of results."""


class ListCisScanResultsAggregatedByChecksResponseDict(TypedDict):
    check_aggregations: NotRequired[list[CisCheckAggregationDict]]
    next_token: NotRequired[str]
