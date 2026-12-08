from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .free_trial_account_info import FreeTrialAccountInfo, FreeTrialAccountInfoDict
from .free_trial_info_error import FreeTrialInfoError, FreeTrialInfoErrorDict


class BatchGetFreeTrialInfoResponse(SdkBaseModel):
    accounts: list[FreeTrialAccountInfo]
    """An array of objects that provide Amazon Inspector free trial details for each of the requested accounts."""

    failed_accounts: list[FreeTrialInfoError] = Field(alias="failedAccounts")
    """An array of objects detailing any accounts that free trial data could not be returned for."""


class BatchGetFreeTrialInfoResponseDict(TypedDict):
    accounts: list[FreeTrialAccountInfoDict]
    failed_accounts: list[FreeTrialInfoErrorDict]
