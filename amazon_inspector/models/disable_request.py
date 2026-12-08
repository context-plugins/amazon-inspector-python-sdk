from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableRequest(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """An array of account IDs you want to disable Amazon Inspector scans for."""

    resource_types: Optional[list[str]] = Field(default=UNSET, alias="resourceTypes")
    """The resource scan types you want to disable."""


class DisableRequestDict(TypedDict):
    account_ids: NotRequired[list[str]]
    resource_types: NotRequired[list[str]]
