from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class AccountAggregationResponse(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")
    exploit_available_count: Optional[int] = Field(default=UNSET, alias="exploitAvailableCount")
    """The number of findings that have an exploit available."""

    fix_available_count: Optional[int] = Field(default=UNSET, alias="fixAvailableCount")
    """Details about the number of fixes."""


class AccountAggregationResponseDict(TypedDict):
    account_id: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
    exploit_available_count: NotRequired[int]
    fix_available_count: NotRequired[int]
