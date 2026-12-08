from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AmiTagFilter(SdkBaseModel):
    key: str
    """The tag key to match against an AMI's tags."""

    value: Optional[str] = UNSET
    """The tag value to match against an AMI's tags. If omitted, the filter matches on the tag key alone."""


class AmiTagFilterDict(TypedDict):
    key: str
    value: NotRequired[str]
