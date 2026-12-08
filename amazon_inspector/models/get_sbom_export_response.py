from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination import Destination, DestinationDict
from .resource_filter_criteria import ResourceFilterCriteria, ResourceFilterCriteriaDict


class GetSbomExportResponse(SdkBaseModel):
    report_id: Optional[str] = Field(default=UNSET, alias="reportId")
    """The report ID of the software bill of materials (SBOM) report."""

    format: Optional[str] = UNSET
    """The format of the software bill of materials (SBOM) report."""

    status: Optional[str] = UNSET
    """The status of the software bill of materials (SBOM) report."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """An error code."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """An error message."""

    s3_destination: Optional[Destination] = Field(default=UNSET, alias="s3Destination")
    filter_criteria: Optional[ResourceFilterCriteria] = Field(default=UNSET, alias="filterCriteria")


class GetSbomExportResponseDict(TypedDict):
    report_id: NotRequired[str]
    format: NotRequired[str]
    status: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
    s3_destination: NotRequired[DestinationDict]
    filter_criteria: NotRequired[ResourceFilterCriteriaDict]
