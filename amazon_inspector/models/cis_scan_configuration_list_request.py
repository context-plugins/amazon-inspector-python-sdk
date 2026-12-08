from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sort_by_cis_scan_configuration_list_request import SortByCisScanConfigurationListRequestOrStr
from .enums.sort_order_cis_scan_configuration_list_request import SortOrderCisScanConfigurationListRequestOrStr
from .list_cis_scan_configurations_filter_criteria import (
    ListCisScanConfigurationsFilterCriteria,
    ListCisScanConfigurationsFilterCriteriaDict,
)


class CisScanConfigurationListRequest(SdkBaseModel):
    filter_criteria: Optional[ListCisScanConfigurationsFilterCriteria] = Field(default=UNSET, alias="filterCriteria")
    sort_by: Optional[SortByCisScanConfigurationListRequestOrStr] = Field(default=UNSET, alias="sortBy")
    """The CIS scan configuration sort by order."""

    sort_order: Optional[SortOrderCisScanConfigurationListRequestOrStr] = Field(default=UNSET, alias="sortOrder")
    """The CIS scan configuration sort order order."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from a previous request that's used to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of CIS scan configurations to be returned in a single page of results."""


class CisScanConfigurationListRequestDict(TypedDict):
    filter_criteria: NotRequired[ListCisScanConfigurationsFilterCriteriaDict]
    sort_by: NotRequired[SortByCisScanConfigurationListRequestOrStr]
    sort_order: NotRequired[SortOrderCisScanConfigurationListRequestOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
