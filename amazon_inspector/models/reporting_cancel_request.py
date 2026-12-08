from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ReportingCancelRequest(SdkBaseModel):
    report_id: str = Field(alias="reportId")
    """The ID of the report to be canceled."""


class ReportingCancelRequestDict(TypedDict):
    report_id: str
