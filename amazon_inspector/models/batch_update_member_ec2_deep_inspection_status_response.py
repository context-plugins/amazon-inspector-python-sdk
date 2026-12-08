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


class BatchUpdateMemberEc2DeepInspectionStatusResponse(SdkBaseModel):
    account_ids: Optional[list[MemberAccountEc2DeepInspectionStatusState]] = Field(default=UNSET, alias="accountIds")
    """An array of objects that provide details for each of the accounts that Amazon Inspector deep inspection status
    was successfully changed for."""

    failed_account_ids: Optional[list[FailedMemberAccountEc2DeepInspectionStatusState]] = Field(
        default=UNSET, alias="failedAccountIds"
    )
    """An array of objects that provide details for each of the accounts that Amazon Inspector deep inspection status
    could not be successfully changed for."""


class BatchUpdateMemberEc2DeepInspectionStatusResponseDict(TypedDict):
    account_ids: NotRequired[list[MemberAccountEc2DeepInspectionStatusStateDict]]
    failed_account_ids: NotRequired[list[FailedMemberAccountEc2DeepInspectionStatusStateDict]]
