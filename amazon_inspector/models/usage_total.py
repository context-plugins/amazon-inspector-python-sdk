from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .usage import Usage, UsageDict


class UsageTotal(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account ID of the account that usage data was retrieved for."""

    usage: Optional[list[Usage]] = UNSET
    """An object representing the total usage for an account."""


class UsageTotalDict(TypedDict):
    account_id: NotRequired[str]
    usage: NotRequired[list[UsageDict]]
