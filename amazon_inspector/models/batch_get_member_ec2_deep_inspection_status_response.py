from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_member_account_ec2_deep_inspection_status_state import (
    FailedMemberAccountEc2DeepInspectionStatusState,
    FailedMemberAccountEc2DeepInspectionStatusStateDict,
)
from .member_account_ec2_deep_inspection_status_state import (
    MemberAccountEc2DeepInspectionStatusState,
    MemberAccountEc2DeepInspectionStatusStateDict,
)


class BatchGetMemberEc2DeepInspectionStatusResponse(SdkBaseModel):
    account_ids: Optional[list[MemberAccountEc2DeepInspectionStatusState]] = Field(default=UNSET, alias="accountIds")
    """An array of objects that provide details on the activation status of Amazon Inspector deep inspection for each of
    the requested accounts."""

    failed_account_ids: Optional[list[FailedMemberAccountEc2DeepInspectionStatusState]] = Field(
        default=UNSET, alias="failedAccountIds"
    )
    """An array of objects that provide details on any accounts that failed to activate Amazon Inspector deep inspection
    and why."""


class BatchGetMemberEc2DeepInspectionStatusResponseDict(TypedDict):
    account_ids: NotRequired[list[MemberAccountEc2DeepInspectionStatusStateDict]]
    failed_account_ids: NotRequired[list[FailedMemberAccountEc2DeepInspectionStatusStateDict]]
