from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_scan_result_details_filter_criteria import (
    CisScanResultDetailsFilterCriteria,
    CisScanResultDetailsFilterCriteriaDict,
)
from .enums.sort_by import SortByOrStr
from .enums.sort_order import SortOrderOrStr


class CisScanResultDetailsGetRequest(SdkBaseModel):
    scan_arn: str = Field(alias="scanArn")
    """The scan ARN."""

    target_resource_id: str = Field(alias="targetResourceId")
    """The target resource ID."""

    account_id: str = Field(alias="accountId")
    """The account ID."""

    filter_criteria: Optional[CisScanResultDetailsFilterCriteria] = Field(default=UNSET, alias="filterCriteria")
    sort_by: Optional[SortByOrStr] = Field(default=UNSET, alias="sortBy")
    """The sort by order."""

    sort_order: Optional[SortOrderOrStr] = Field(default=UNSET, alias="sortOrder")
    """The sort order."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from a previous request that's used to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of CIS scan result details to be returned in a single page of results."""


class CisScanResultDetailsGetRequestDict(TypedDict):
    scan_arn: str
    target_resource_id: str
    account_id: str
    filter_criteria: NotRequired[CisScanResultDetailsFilterCriteriaDict]
    sort_by: NotRequired[SortByOrStr]
    sort_order: NotRequired[SortOrderOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
