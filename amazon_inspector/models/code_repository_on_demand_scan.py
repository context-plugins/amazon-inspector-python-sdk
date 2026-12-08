from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .scan_status import ScanStatus, ScanStatusDict


class CodeRepositoryOnDemandScan(SdkBaseModel):
    last_scanned_commit_id: Optional[str] = Field(default=UNSET, alias="lastScannedCommitId")
    """The ID of the last commit that was scanned during an on-demand scan."""

    last_scan_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastScanAt")
    """The timestamp when the last on-demand scan was performed."""

    scan_status: Optional[ScanStatus] = Field(default=UNSET, alias="scanStatus")


class CodeRepositoryOnDemandScanDict(TypedDict):
    last_scanned_commit_id: NotRequired[str]
    last_scan_at: NotRequired[RFC3339DateTime]
    scan_status: NotRequired[ScanStatusDict]
