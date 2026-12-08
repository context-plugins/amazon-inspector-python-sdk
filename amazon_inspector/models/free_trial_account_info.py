from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .free_trial_info import FreeTrialInfo, FreeTrialInfoDict


class FreeTrialAccountInfo(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The account associated with the Amazon Inspector free trial information."""

    free_trial_info: list[FreeTrialInfo] = Field(alias="freeTrialInfo")
    """Contains information about the Amazon Inspector free trial for an account."""


class FreeTrialAccountInfoDict(TypedDict):
    account_id: str
    free_trial_info: list[FreeTrialInfoDict]
