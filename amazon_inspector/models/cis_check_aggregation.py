from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.level import LevelOrStr
from .status_counts import StatusCounts, StatusCountsDict


class CisCheckAggregation(SdkBaseModel):
    scan_arn: str = Field(alias="scanArn")
    """The scan ARN for the CIS check scan ARN."""

    check_id: Optional[str] = Field(default=UNSET, alias="checkId")
    """The check ID for the CIS check."""

    title: Optional[str] = UNSET
    """The CIS check title."""

    check_description: Optional[str] = Field(default=UNSET, alias="checkDescription")
    """The description for the CIS check."""

    level: Optional[LevelOrStr] = UNSET
    """The CIS check level."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account ID for the CIS check."""

    status_counts: Optional[StatusCounts] = Field(default=UNSET, alias="statusCounts")
    platform: Optional[str] = UNSET
    """The CIS check platform."""


class CisCheckAggregationDict(TypedDict):
    scan_arn: str
    check_id: NotRequired[str]
    title: NotRequired[str]
    check_description: NotRequired[str]
    level: NotRequired[LevelOrStr]
    account_id: NotRequired[str]
    status_counts: NotRequired[StatusCountsDict]
    platform: NotRequired[str]
