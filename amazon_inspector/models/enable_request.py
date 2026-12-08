from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnableRequest(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """A list of account IDs you want to enable Amazon Inspector scans for."""

    resource_types: list[str] = Field(alias="resourceTypes")
    """The resource scan types you want to enable."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The idempotency token for the request."""


class EnableRequestDict(TypedDict):
    account_ids: NotRequired[list[str]]
    resource_types: list[str]
    client_token: NotRequired[str]
