from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelSbomExportResponse(SdkBaseModel):
    report_id: Optional[str] = Field(default=UNSET, alias="reportId")
    """The report ID of the canceled SBOM export."""


class CancelSbomExportResponseDict(TypedDict):
    report_id: NotRequired[str]
