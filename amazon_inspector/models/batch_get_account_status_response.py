from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_state import AccountState, AccountStateDict
from .failed_account import FailedAccount, FailedAccountDict


class BatchGetAccountStatusResponse(SdkBaseModel):
    accounts: list[AccountState]
    """An array of objects that provide details on the status of Amazon Inspector for each of the requested accounts."""

    failed_accounts: Optional[list[FailedAccount]] = Field(default=UNSET, alias="failedAccounts")
    """An array of objects detailing any accounts that failed to enable Amazon Inspector and why."""


class BatchGetAccountStatusResponseDict(TypedDict):
    accounts: list[AccountStateDict]
    failed_accounts: NotRequired[list[FailedAccountDict]]
