from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DelegatedadminaccountsEnableRequest(SdkBaseModel):
    delegated_admin_account_id: str = Field(alias="delegatedAdminAccountId")
    """The Amazon Web Services account ID of the Amazon Inspector delegated administrator."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The idempotency token for the request."""


class DelegatedadminaccountsEnableRequestDict(TypedDict):
    delegated_admin_account_id: str
    client_token: NotRequired[str]
