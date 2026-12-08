from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DelegatedAdminAccount(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID of the Amazon Inspector delegated administrator for your organization."""

    status: Optional[str] = UNSET
    """The status of the Amazon Inspector delegated administrator."""


class DelegatedAdminAccountDict(TypedDict):
    account_id: NotRequired[str]
    status: NotRequired[str]
