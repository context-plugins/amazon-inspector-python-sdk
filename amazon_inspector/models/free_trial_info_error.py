from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FreeTrialInfoError(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The account associated with the Amazon Inspector free trial information."""

    code: str
    """The error code."""

    message: str
    """The error message returned."""


class FreeTrialInfoErrorDict(TypedDict):
    account_id: str
    code: str
    message: str
