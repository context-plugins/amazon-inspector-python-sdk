from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.detail_level import DetailLevelOrStr
from .enums.sort_by_cis_scan_list_request import SortByCisScanListRequestOrStr
from .enums.sort_order_cis_scan_list_request import SortOrderCisScanListRequestOrStr
from .list_cis_scans_filter_criteria import ListCisScansFilterCriteria, ListCisScansFilterCriteriaDict


class CisScanListRequest(SdkBaseModel):
    filter_criteria: Optional[ListCisScansFilterCriteria] = Field(default=UNSET, alias="filterCriteria")
    detail_level: Optional[DetailLevelOrStr] = Field(default=UNSET, alias="detailLevel")
    """The detail applied to the CIS scan."""

    sort_by: Optional[SortByCisScanListRequestOrStr] = Field(default=UNSET, alias="sortBy")
    """The CIS scans sort by order."""

    sort_order: Optional[SortOrderCisScanListRequestOrStr] = Field(default=UNSET, alias="sortOrder")
    """The CIS scans sort order."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from a previous request that's used to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to be returned."""


class CisScanListRequestDict(TypedDict):
    filter_criteria: NotRequired[ListCisScansFilterCriteriaDict]
    detail_level: NotRequired[DetailLevelOrStr]
    sort_by: NotRequired[SortByCisScanListRequestOrStr]
    sort_order: NotRequired[SortOrderCisScanListRequestOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
