from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member import Member, MemberDict


class ListMembersResponse(SdkBaseModel):
    members: Optional[list[Member]] = UNSET
    """An object that contains details for each member account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class ListMembersResponseDict(TypedDict):
    members: NotRequired[list[MemberDict]]
    next_token: NotRequired[str]
