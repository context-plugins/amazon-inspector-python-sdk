from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_finding_status_filter import CisFindingStatusFilter, CisFindingStatusFilterDict
from .cis_security_level_filter import CisSecurityLevelFilter, CisSecurityLevelFilterDict
from .cis_string_filter import CisStringFilter, CisStringFilterDict


class CisScanResultDetailsFilterCriteria(SdkBaseModel):
    finding_status_filters: Optional[list[CisFindingStatusFilter]] = Field(default=UNSET, alias="findingStatusFilters")
    """The criteria's finding status filters."""

    check_id_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="checkIdFilters")
    """The criteria's check ID filters."""

    title_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="titleFilters")
    """The criteria's title filters."""

    security_level_filters: Optional[list[CisSecurityLevelFilter]] = Field(default=UNSET, alias="securityLevelFilters")
    """The criteria's security level filters. . Security level refers to the Benchmark levels that CIS assigns to a
    profile."""

    finding_arn_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="findingArnFilters")
    """The criteria's finding ARN filters."""


class CisScanResultDetailsFilterCriteriaDict(TypedDict):
    finding_status_filters: NotRequired[list[CisFindingStatusFilterDict]]
    check_id_filters: NotRequired[list[CisStringFilterDict]]
    title_filters: NotRequired[list[CisStringFilterDict]]
    security_level_filters: NotRequired[list[CisSecurityLevelFilterDict]]
    finding_arn_filters: NotRequired[list[CisStringFilterDict]]
