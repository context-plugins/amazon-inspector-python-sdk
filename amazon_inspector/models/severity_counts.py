from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SeverityCounts(SdkBaseModel):
    all: Optional[int] = UNSET
    """The total count of findings from all severities."""

    medium: Optional[int] = UNSET
    """The total count of medium severity findings."""

    high: Optional[int] = UNSET
    """The total count of high severity findings."""

    critical: Optional[int] = UNSET
    """The total count of critical severity findings."""

    low: Optional[int] = UNSET
    """The total count of low severity findings."""

    informational: Optional[int] = UNSET
    """The total count of informational severity findings."""

    untriaged: Optional[int] = UNSET
    """The total count of untriaged findings."""


class SeverityCountsDict(TypedDict):
    all: NotRequired[int]
    medium: NotRequired[int]
    high: NotRequired[int]
    critical: NotRequired[int]
    low: NotRequired[int]
    informational: NotRequired[int]
    untriaged: NotRequired[int]
