from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_scan_results_aggregated_by_checks_filter_criteria import (
    CisScanResultsAggregatedByChecksFilterCriteria,
    CisScanResultsAggregatedByChecksFilterCriteriaDict,
)
from .enums.sort_by_cis_scan_result_check_list_request import SortByCisScanResultCheckListRequestOrStr
from .enums.sort_order import SortOrderOrStr


class CisScanResultCheckListRequest(SdkBaseModel):
    scan_arn: str = Field(alias="scanArn")
    """The scan ARN."""

    filter_criteria: Optional[CisScanResultsAggregatedByChecksFilterCriteria] = Field(
        default=UNSET, alias="filterCriteria"
    )
    sort_by: Optional[SortByCisScanResultCheckListRequestOrStr] = Field(default=UNSET, alias="sortBy")
    """The sort by order."""

    sort_order: Optional[SortOrderOrStr] = Field(default=UNSET, alias="sortOrder")
    """The sort order."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from a previous request that's used to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of scan results aggregated by checks to be returned in a single page of results."""


class CisScanResultCheckListRequestDict(TypedDict):
    scan_arn: str
    filter_criteria: NotRequired[CisScanResultsAggregatedByChecksFilterCriteriaDict]
    sort_by: NotRequired[SortByCisScanResultCheckListRequestOrStr]
    sort_order: NotRequired[SortOrderOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
