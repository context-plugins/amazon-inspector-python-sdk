from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Attribute(SdkBaseModel):
    key: str
    """The attribute key."""

    value: Optional[str] = UNSET
    """The value assigned to the attribute key."""


class AttributeDict(TypedDict):
    key: str
    value: NotRequired[str]
