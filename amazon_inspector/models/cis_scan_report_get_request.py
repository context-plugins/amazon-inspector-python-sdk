from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.report_format import ReportFormatOrStr


class CisScanReportGetRequest(SdkBaseModel):
    scan_arn: str = Field(alias="scanArn")
    """The scan ARN."""

    target_accounts: Optional[list[str]] = Field(default=UNSET, alias="targetAccounts")
    """The target accounts."""

    report_format: Optional[ReportFormatOrStr] = Field(default=UNSET, alias="reportFormat")
    """The format of the report. Valid values are PDF and CSV. If no value is specified, the report format defaults to
    PDF."""


class CisScanReportGetRequestDict(TypedDict):
    scan_arn: str
    target_accounts: NotRequired[list[str]]
    report_format: NotRequired[ReportFormatOrStr]
