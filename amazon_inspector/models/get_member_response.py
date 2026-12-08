from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member import Member, MemberDict


class GetMemberResponse(SdkBaseModel):
    member: Optional[Member] = UNSET


class GetMemberResponseDict(TypedDict):
    member: NotRequired[MemberDict]
