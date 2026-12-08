from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AtigData(SdkBaseModel):
    first_seen: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstSeen")
    """The date and time this vulnerability was first observed."""

    last_seen: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastSeen")
    """The date and time this vulnerability was last observed."""

    targets: Optional[list[str]] = UNSET
    """The commercial sectors this vulnerability targets."""

    ttps: Optional[list[str]] = UNSET
    """The MITRE ATT&amp;CK tactics, techniques, and procedures (TTPs) associated with vulnerability."""


class AtigDataDict(TypedDict):
    first_seen: NotRequired[RFC3339DateTime]
    last_seen: NotRequired[RFC3339DateTime]
    targets: NotRequired[list[str]]
    ttps: NotRequired[list[str]]
