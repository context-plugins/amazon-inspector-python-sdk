from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class TitleAggregationResponse(SdkBaseModel):
    title: str
    """The title that the findings were aggregated on."""

    vulnerability_id: Optional[str] = Field(default=UNSET, alias="vulnerabilityId")
    """The vulnerability ID of the finding."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The ID of the Amazon Web Services account associated with the findings."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")


class TitleAggregationResponseDict(TypedDict):
    title: str
    vulnerability_id: NotRequired[str]
    account_id: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
