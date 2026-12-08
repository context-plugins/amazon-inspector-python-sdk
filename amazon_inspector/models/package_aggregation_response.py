from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class PackageAggregationResponse(SdkBaseModel):
    package_name: str = Field(alias="packageName")
    """The name of the operating system package."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The ID of the Amazon Web Services account associated with the findings."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")


class PackageAggregationResponseDict(TypedDict):
    package_name: str
    account_id: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
