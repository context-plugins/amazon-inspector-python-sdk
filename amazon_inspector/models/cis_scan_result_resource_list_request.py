from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_scan_results_aggregated_by_target_resource_filter_criteria import (
    CisScanResultsAggregatedByTargetResourceFilterCriteria,
    CisScanResultsAggregatedByTargetResourceFilterCriteriaDict,
)
from .enums.sort_by_cis_scan_result_resource_list_request import SortByCisScanResultResourceListRequestOrStr
from .enums.sort_order import SortOrderOrStr


class CisScanResultResourceListRequest(SdkBaseModel):
    scan_arn: str = Field(alias="scanArn")
    """The scan ARN."""

    filter_criteria: Optional[CisScanResultsAggregatedByTargetResourceFilterCriteria] = Field(
        default=UNSET, alias="filterCriteria"
    )
    sort_by: Optional[SortByCisScanResultResourceListRequestOrStr] = Field(default=UNSET, alias="sortBy")
    """The sort by order."""

    sort_order: Optional[SortOrderOrStr] = Field(default=UNSET, alias="sortOrder")
    """The sort order."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from a previous request that's used to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of scan results aggregated by a target resource to be returned in a single page of results."""


class CisScanResultResourceListRequestDict(TypedDict):
    scan_arn: str
    filter_criteria: NotRequired[CisScanResultsAggregatedByTargetResourceFilterCriteriaDict]
    sort_by: NotRequired[SortByCisScanResultResourceListRequestOrStr]
    sort_order: NotRequired[SortOrderOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
