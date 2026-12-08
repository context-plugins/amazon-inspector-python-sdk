from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DelegatedAdmin(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID of the Amazon Inspector delegated administrator for your organization."""

    relationship_status: Optional[str] = Field(default=UNSET, alias="relationshipStatus")
    """The status of the Amazon Inspector delegated administrator."""


class DelegatedAdminDict(TypedDict):
    account_id: NotRequired[str]
    relationship_status: NotRequired[str]
