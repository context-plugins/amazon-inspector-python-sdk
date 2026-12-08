from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination import Destination, DestinationDict
from .filter_criteria import FilterCriteria, FilterCriteriaDict


class ReportingCreateRequest(SdkBaseModel):
    filter_criteria: Optional[FilterCriteria] = Field(default=UNSET, alias="filterCriteria")
    report_format: str = Field(alias="reportFormat")
    """The format to generate the report in."""

    s3_destination: Destination = Field(alias="s3Destination")


class ReportingCreateRequestDict(TypedDict):
    filter_criteria: NotRequired[FilterCriteriaDict]
    report_format: str
    s3_destination: DestinationDict
