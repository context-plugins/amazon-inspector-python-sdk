from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagFilter(SdkBaseModel):
    comparison: Literal["EQUALS"] = "EQUALS"
    """The tag filter comparison value."""

    key: str
    """The tag filter key."""

    value: str
    """The tag filter value."""


class TagFilterDict(TypedDict):
    comparison: Literal["EQUALS"]
    key: str
    value: str
