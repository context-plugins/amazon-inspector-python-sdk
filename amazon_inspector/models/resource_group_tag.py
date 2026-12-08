from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceGroupTag(SdkBaseModel):
    key: str
    """A tag key."""

    value: Optional[str] = UNSET
    """The value assigned to a tag key."""


class ResourceGroupTagDict(TypedDict):
    key: str
    value: NotRequired[str]
