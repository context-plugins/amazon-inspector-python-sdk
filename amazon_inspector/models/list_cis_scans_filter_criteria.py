from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_date_filter import CisDateFilter, CisDateFilterDict
from .cis_number_filter import CisNumberFilter, CisNumberFilterDict
from .cis_scan_status_filter import CisScanStatusFilter, CisScanStatusFilterDict
from .cis_string_filter import CisStringFilter, CisStringFilterDict
from .tag_filter import TagFilter, TagFilterDict


class ListCisScansFilterCriteria(SdkBaseModel):
    scan_name_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="scanNameFilters")
    """The list of scan name filters."""

    target_resource_tag_filters: Optional[list[TagFilter]] = Field(default=UNSET, alias="targetResourceTagFilters")
    """The list of target resource tag filters."""

    target_resource_id_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="targetResourceIdFilters")
    """The list of target resource ID filters."""

    scan_status_filters: Optional[list[CisScanStatusFilter]] = Field(default=UNSET, alias="scanStatusFilters")
    """The list of scan status filters."""

    scan_at_filters: Optional[list[CisDateFilter]] = Field(default=UNSET, alias="scanAtFilters")
    """The list of scan at filters."""

    scan_configuration_arn_filters: Optional[list[CisStringFilter]] = Field(
        default=UNSET, alias="scanConfigurationArnFilters"
    )
    """The list of scan configuration ARN filters."""

    scan_arn_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="scanArnFilters")
    """The list of scan ARN filters."""

    scheduled_by_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="scheduledByFilters")
    """The list of scheduled by filters."""

    failed_checks_filters: Optional[list[CisNumberFilter]] = Field(default=UNSET, alias="failedChecksFilters")
    """The list of failed checks filters."""

    target_account_id_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="targetAccountIdFilters")
    """The list of target account ID filters."""


class ListCisScansFilterCriteriaDict(TypedDict):
    scan_name_filters: NotRequired[list[CisStringFilterDict]]
    target_resource_tag_filters: NotRequired[list[TagFilterDict]]
    target_resource_id_filters: NotRequired[list[CisStringFilterDict]]
    scan_status_filters: NotRequired[list[CisScanStatusFilterDict]]
    scan_at_filters: NotRequired[list[CisDateFilterDict]]
    scan_configuration_arn_filters: NotRequired[list[CisStringFilterDict]]
    scan_arn_filters: NotRequired[list[CisStringFilterDict]]
    scheduled_by_filters: NotRequired[list[CisStringFilterDict]]
    failed_checks_filters: NotRequired[list[CisNumberFilterDict]]
    target_account_id_filters: NotRequired[list[CisStringFilterDict]]
