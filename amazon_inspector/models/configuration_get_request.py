from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConfigurationGetRequest(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The 12-digit Amazon Web Services account ID of the member account whose scan configuration you want to retrieve.
    When specified, you must be the delegated administrator for this member account. If not specified, the operation
    returns your own configuration."""


class ConfigurationGetRequestDict(TypedDict):
    account_id: NotRequired[str]
