from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_get_cis_scan_report_response import StatusGetCisScanReportResponseOrStr


class GetCisScanReportResponse(SdkBaseModel):
    url: Optional[str] = UNSET
    """The URL where a PDF or CSV of the CIS scan report can be downloaded."""

    status: Optional[StatusGetCisScanReportResponseOrStr] = UNSET
    """The status."""


class GetCisScanReportResponseDict(TypedDict):
    url: NotRequired[str]
    status: NotRequired[StatusGetCisScanReportResponseOrStr]
