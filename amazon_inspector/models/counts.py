from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Counts(SdkBaseModel):
    count: Optional[int] = UNSET
    """The number of resources."""

    group_key: Optional[str] = Field(default=UNSET, alias="groupKey")
    """The key associated with this group"""


class CountsDict(TypedDict):
    count: NotRequired[int]
    group_key: NotRequired[str]
