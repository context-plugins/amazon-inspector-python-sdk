from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_number_filter import CisNumberFilter, CisNumberFilterDict
from .cis_result_status_filter import CisResultStatusFilter, CisResultStatusFilterDict
from .cis_string_filter import CisStringFilter, CisStringFilterDict
from .cis_target_status_filter import CisTargetStatusFilter, CisTargetStatusFilterDict
from .cis_target_status_reason_filter import CisTargetStatusReasonFilter, CisTargetStatusReasonFilterDict
from .tag_filter import TagFilter, TagFilterDict


class CisScanResultsAggregatedByTargetResourceFilterCriteria(SdkBaseModel):
    account_id_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="accountIdFilters")
    """The criteria's account ID filters."""

    status_filters: Optional[list[CisResultStatusFilter]] = Field(default=UNSET, alias="statusFilters")
    """The criteria's status filter."""

    check_id_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="checkIdFilters")
    """The criteria's check ID filters."""

    target_resource_id_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="targetResourceIdFilters")
    """The criteria's target resource ID filters."""

    target_resource_tag_filters: Optional[list[TagFilter]] = Field(default=UNSET, alias="targetResourceTagFilters")
    """The criteria's target resource tag filters."""

    platform_filters: Optional[list[CisStringFilter]] = Field(default=UNSET, alias="platformFilters")
    """The criteria's platform filters."""

    target_status_filters: Optional[list[CisTargetStatusFilter]] = Field(default=UNSET, alias="targetStatusFilters")
    """The criteria's target status filters."""

    target_status_reason_filters: Optional[list[CisTargetStatusReasonFilter]] = Field(
        default=UNSET, alias="targetStatusReasonFilters"
    )
    """The criteria's target status reason filters."""

    failed_checks_filters: Optional[list[CisNumberFilter]] = Field(default=UNSET, alias="failedChecksFilters")
    """The criteria's failed checks filters."""


class CisScanResultsAggregatedByTargetResourceFilterCriteriaDict(TypedDict):
    account_id_filters: NotRequired[list[CisStringFilterDict]]
    status_filters: NotRequired[list[CisResultStatusFilterDict]]
    check_id_filters: NotRequired[list[CisStringFilterDict]]
    target_resource_id_filters: NotRequired[list[CisStringFilterDict]]
    target_resource_tag_filters: NotRequired[list[TagFilterDict]]
    platform_filters: NotRequired[list[CisStringFilterDict]]
    target_status_filters: NotRequired[list[CisTargetStatusFilterDict]]
    target_status_reason_filters: NotRequired[list[CisTargetStatusReasonFilterDict]]
    failed_checks_filters: NotRequired[list[CisNumberFilterDict]]
