from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EnableDelegatedAdminAccountResponse(SdkBaseModel):
    delegated_admin_account_id: str = Field(alias="delegatedAdminAccountId")
    """The Amazon Web Services account ID of the successfully Amazon Inspector delegated administrator."""


class EnableDelegatedAdminAccountResponseDict(TypedDict):
    delegated_admin_account_id: str
