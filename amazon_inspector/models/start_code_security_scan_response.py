from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_start_code_security_scan_response import StatusStartCodeSecurityScanResponseOrStr


class StartCodeSecurityScanResponse(SdkBaseModel):
    scan_id: Optional[str] = Field(default=UNSET, alias="scanId")
    """The unique identifier of the initiated scan."""

    status: Optional[StatusStartCodeSecurityScanResponseOrStr] = UNSET
    """The current status of the initiated scan."""


class StartCodeSecurityScanResponseDict(TypedDict):
    scan_id: NotRequired[str]
    status: NotRequired[StatusStartCodeSecurityScanResponseOrStr]
