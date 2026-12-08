from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StatusCounts(SdkBaseModel):
    failed: Optional[int] = UNSET
    """The number of checks that failed."""

    skipped: Optional[int] = UNSET
    """The number of checks that were skipped."""

    passed: Optional[int] = UNSET
    """The number of checks that passed."""


class StatusCountsDict(TypedDict):
    failed: NotRequired[int]
    skipped: NotRequired[int]
    passed: NotRequired[int]
