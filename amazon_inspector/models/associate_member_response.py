from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssociateMemberResponse(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The Amazon Web Services account ID of the successfully associated member account."""


class AssociateMemberResponseDict(TypedDict):
    account_id: str
