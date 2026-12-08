from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DelegatedadminaccountsDisableRequest(SdkBaseModel):
    delegated_admin_account_id: str = Field(alias="delegatedAdminAccountId")
    """The Amazon Web Services account ID of the current Amazon Inspector delegated administrator."""


class DelegatedadminaccountsDisableRequestDict(TypedDict):
    delegated_admin_account_id: str
