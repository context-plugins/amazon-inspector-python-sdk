from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Member(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID of the member account."""

    relationship_status: Optional[str] = Field(default=UNSET, alias="relationshipStatus")
    """The status of the member account."""

    delegated_admin_account_id: Optional[str] = Field(default=UNSET, alias="delegatedAdminAccountId")
    """The Amazon Web Services account ID of the Amazon Inspector delegated administrator for this member account."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """A timestamp showing when the status of this member was last updated."""


class MemberDict(TypedDict):
    account_id: NotRequired[str]
    relationship_status: NotRequired[str]
    delegated_admin_account_id: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
