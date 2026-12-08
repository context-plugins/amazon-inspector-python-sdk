from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityGroup(SdkBaseModel):
    group_name: Optional[str] = Field(default=UNSET, alias="groupName")
    """The name of the security group."""

    group_id: Optional[str] = Field(default=UNSET, alias="groupId")
    """The ID of the security group."""


class SecurityGroupDict(TypedDict):
    group_name: NotRequired[str]
    group_id: NotRequired[str]
