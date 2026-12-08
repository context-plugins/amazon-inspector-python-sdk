from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSbomExportResponse(SdkBaseModel):
    report_id: Optional[str] = Field(default=UNSET, alias="reportId")
    """The report ID for the software bill of materials (SBOM) report."""


class CreateSbomExportResponseDict(TypedDict):
    report_id: NotRequired[str]
