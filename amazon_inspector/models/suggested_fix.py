from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuggestedFix(SdkBaseModel):
    description: Optional[str] = UNSET
    """The fix's description."""

    code: Optional[str] = UNSET
    """The fix's code."""


class SuggestedFixDict(TypedDict):
    description: NotRequired[str]
    code: NotRequired[str]
