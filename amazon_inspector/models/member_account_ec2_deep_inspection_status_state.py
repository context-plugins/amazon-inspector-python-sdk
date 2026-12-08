from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemberAccountEc2DeepInspectionStatusState(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The unique identifier for the Amazon Web Services account of the organization member"""

    status: Optional[str] = UNSET
    """The state of Amazon Inspector deep inspection in the member account."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message explaining why the account failed to activate Amazon Inspector deep inspection."""


class MemberAccountEc2DeepInspectionStatusStateDict(TypedDict):
    account_id: str
    status: NotRequired[str]
    error_message: NotRequired[str]
