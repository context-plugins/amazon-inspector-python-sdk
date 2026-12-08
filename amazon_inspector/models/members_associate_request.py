from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MembersAssociateRequest(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The Amazon Web Services account ID of the member account to be associated."""


class MembersAssociateRequestDict(TypedDict):
    account_id: str
