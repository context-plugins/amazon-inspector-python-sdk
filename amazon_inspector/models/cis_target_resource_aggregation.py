from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.target_status import TargetStatusOrStr
from .enums.target_status_reason import TargetStatusReasonOrStr
from .status_counts import StatusCounts, StatusCountsDict


class CisTargetResourceAggregation(SdkBaseModel):
    scan_arn: str = Field(alias="scanArn")
    """The scan ARN for the CIS target resource."""

    target_resource_id: Optional[str] = Field(default=UNSET, alias="targetResourceId")
    """The ID of the target resource."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account ID for the CIS target resource."""

    target_resource_tags: Optional[dict[str, Any]] = Field(default=UNSET, alias="targetResourceTags")
    """The tag for the target resource."""

    status_counts: Optional[StatusCounts] = Field(default=UNSET, alias="statusCounts")
    platform: Optional[str] = UNSET
    """The platform for the CIS target resource."""

    target_status: Optional[TargetStatusOrStr] = Field(default=UNSET, alias="targetStatus")
    """The status of the target resource."""

    target_status_reason: Optional[TargetStatusReasonOrStr] = Field(default=UNSET, alias="targetStatusReason")
    """The reason for the target resource."""


class CisTargetResourceAggregationDict(TypedDict):
    scan_arn: str
    target_resource_id: NotRequired[str]
    account_id: NotRequired[str]
    target_resource_tags: NotRequired[dict[str, Any]]
    status_counts: NotRequired[StatusCountsDict]
    platform: NotRequired[str]
    target_status: NotRequired[TargetStatusOrStr]
    target_status_reason: NotRequired[TargetStatusReasonOrStr]
