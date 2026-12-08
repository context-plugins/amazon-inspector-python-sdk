from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FreetrialinfoBatchgetRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="accountIds")
    """The account IDs to get free trial status for."""


class FreetrialinfoBatchgetRequestDict(TypedDict):
    account_ids: list[str]
