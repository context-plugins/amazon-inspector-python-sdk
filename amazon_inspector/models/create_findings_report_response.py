from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateFindingsReportResponse(SdkBaseModel):
    report_id: Optional[str] = Field(default=UNSET, alias="reportId")
    """The ID of the report."""


class CreateFindingsReportResponseDict(TypedDict):
    report_id: NotRequired[str]
