from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CisDateFilter(SdkBaseModel):
    earliest_scan_start_time: Optional[str] = Field(default=UNSET, alias="earliestScanStartTime")
    """The CIS date filter's earliest scan start time."""

    latest_scan_start_time: Optional[str] = Field(default=UNSET, alias="latestScanStartTime")
    """The CIS date filter's latest scan start time."""


class CisDateFilterDict(TypedDict):
    earliest_scan_start_time: NotRequired[str]
    latest_scan_start_time: NotRequired[str]
