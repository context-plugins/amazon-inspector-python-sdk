from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delegated_admin_account import DelegatedAdminAccount, DelegatedAdminAccountDict


class ListDelegatedAdminAccountsResponse(SdkBaseModel):
    delegated_admin_accounts: Optional[list[DelegatedAdminAccount]] = Field(
        default=UNSET, alias="delegatedAdminAccounts"
    )
    """Details of the Amazon Inspector delegated administrator of your organization."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous
    request to continue listing results after the first page."""


class ListDelegatedAdminAccountsResponseDict(TypedDict):
    delegated_admin_accounts: NotRequired[list[DelegatedAdminAccountDict]]
    next_token: NotRequired[str]
