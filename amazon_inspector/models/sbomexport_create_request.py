from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination import Destination, DestinationDict
from .resource_filter_criteria import ResourceFilterCriteria, ResourceFilterCriteriaDict


class SbomexportCreateRequest(SdkBaseModel):
    resource_filter_criteria: Optional[ResourceFilterCriteria] = Field(default=UNSET, alias="resourceFilterCriteria")
    report_format: str = Field(alias="reportFormat")
    """The output format for the software bill of materials (SBOM) report."""

    s3_destination: Destination = Field(alias="s3Destination")


class SbomexportCreateRequestDict(TypedDict):
    resource_filter_criteria: NotRequired[ResourceFilterCriteriaDict]
    report_format: str
    s3_destination: DestinationDict
