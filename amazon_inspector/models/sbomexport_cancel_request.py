from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SbomexportCancelRequest(SdkBaseModel):
    report_id: str = Field(alias="reportId")
    """The report ID of the SBOM export to cancel."""


class SbomexportCancelRequestDict(TypedDict):
    report_id: str
