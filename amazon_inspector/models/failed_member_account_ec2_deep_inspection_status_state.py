from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailedMemberAccountEc2DeepInspectionStatusState(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The unique identifier for the Amazon Web Services account of the organization member that failed to activate
    Amazon Inspector deep inspection."""

    ec2_scan_status: Optional[str] = Field(default=UNSET, alias="ec2ScanStatus")
    """The status of EC2 scanning in the account that failed to activate Amazon Inspector deep inspection."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message explaining why the account failed to activate Amazon Inspector deep inspection."""


class FailedMemberAccountEc2DeepInspectionStatusStateDict(TypedDict):
    account_id: str
    ec2_scan_status: NotRequired[str]
    error_message: NotRequired[str]
