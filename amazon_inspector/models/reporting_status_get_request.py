from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReportingStatusGetRequest(SdkBaseModel):
    report_id: Optional[str] = Field(default=UNSET, alias="reportId")
    """The ID of the report to retrieve the status of."""


class ReportingStatusGetRequestDict(TypedDict):
    report_id: NotRequired[str]
