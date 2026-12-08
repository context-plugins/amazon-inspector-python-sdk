from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_number_filter import CisNumberFilter, CisNumberFilterDict
from .cis_security_level_filter import CisSecurityLevelFilter, CisSecurityLevelFilterDict
from .cis_string_filter import CisStringFilter, CisStringFilterDict


class CisScanResultsAggregatedByChecksFilterCriteria(SdkBaseModel):
    account_id_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="accountIdFilters")
    """The criteria's account ID filters."""

    check_id_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="checkIdFilters")
    """The criteria's check ID filters."""

    title_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="titleFilters")
    """The criteria's title filters."""

    platform_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="platformFilters")
    """The criteria's platform filters."""

    failed_resources_filters: Optional[list[CisNumberFilter]] = Field(default=UNSET, alias="failedResourcesFilters")
    """The criteria's failed resources filters."""

    security_level_filters: Optional[list[CisSecurityLevelFilter]] = Field(default=UNSET, alias="securityLevelFilters")
    """The criteria's security level filters."""


class CisScanResultsAggregatedByChecksFilterCriteriaDict(TypedDict):
    account_id_filters: NotRequired[list[CisStringFilterDict]]
    check_id_filters: NotRequired[list[CisStringFilterDict]]
    title_filters: NotRequired[list[CisStringFilterDict]]
    platform_filters: NotRequired[list[CisStringFilterDict]]
    failed_resources_filters: NotRequired[list[CisNumberFilterDict]]
    security_level_filters: NotRequired[list[CisSecurityLevelFilterDict]]
