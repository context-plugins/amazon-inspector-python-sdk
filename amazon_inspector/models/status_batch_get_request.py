from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StatusBatchGetRequest(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The 12-digit Amazon Web Services account IDs of the accounts to retrieve Amazon Inspector status for."""


class StatusBatchGetRequestDict(TypedDict):
    account_ids: NotRequired[list[str]]
