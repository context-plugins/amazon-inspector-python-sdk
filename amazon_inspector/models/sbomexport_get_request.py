from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SbomexportGetRequest(SdkBaseModel):
    report_id: str = Field(alias="reportId")
    """The report ID of the SBOM export to get details for."""


class SbomexportGetRequestDict(TypedDict):
    report_id: str
