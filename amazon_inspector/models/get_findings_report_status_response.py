from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination import Destination, DestinationDict
from .filter_criteria import FilterCriteria, FilterCriteriaDict


class GetFindingsReportStatusResponse(SdkBaseModel):
    report_id: Optional[str] = Field(default=UNSET, alias="reportId")
    """The ID of the report."""

    status: Optional[str] = UNSET
    """The status of the report."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code of the report."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message of the report."""

    destination: Optional[Destination] = UNSET
    filter_criteria: Optional[FilterCriteria] = Field(default=UNSET, alias="filterCriteria")


class GetFindingsReportStatusResponseDict(TypedDict):
    report_id: NotRequired[str]
    status: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
    destination: NotRequired[DestinationDict]
    filter_criteria: NotRequired[FilterCriteriaDict]
