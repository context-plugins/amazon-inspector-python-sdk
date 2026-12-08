from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account import Account, AccountDict
from .failed_account import FailedAccount, FailedAccountDict


class DisableResponse(SdkBaseModel):
    accounts: list[Account]
    """Information on the accounts that have had Amazon Inspector scans successfully disabled. Details are provided for
    each account."""

    failed_accounts: Optional[list[FailedAccount]] = Field(default=UNSET, alias="failedAccounts")
    """Information on any accounts for which Amazon Inspector scans could not be disabled. Details are provided for each
    account."""


class DisableResponseDict(TypedDict):
    accounts: list[AccountDict]
    failed_accounts: NotRequired[list[FailedAccountDict]]
