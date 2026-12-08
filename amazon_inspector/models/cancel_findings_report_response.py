from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelFindingsReportResponse(SdkBaseModel):
    report_id: str = Field(alias="reportId")
    """The ID of the canceled report."""


class CancelFindingsReportResponseDict(TypedDict):
    report_id: str
