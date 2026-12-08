from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key import KeyOrStr


class Scope(SdkBaseModel):
    key: Optional[KeyOrStr] = UNSET
    """The type of the scope."""

    value: Optional[str] = UNSET
    """The resource identifier for the specified scope type."""


class ScopeDict(TypedDict):
    key: NotRequired[KeyOrStr]
    value: NotRequired[str]
