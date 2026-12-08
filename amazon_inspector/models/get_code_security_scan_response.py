from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_security_resource import CodeSecurityResource, CodeSecurityResourceDict
from .enums.status_get_code_security_scan_response import StatusGetCodeSecurityScanResponseOrStr


class GetCodeSecurityScanResponse(SdkBaseModel):
    scan_id: Optional[str] = Field(default=UNSET, alias="scanId")
    """The unique identifier of the scan."""

    resource: Optional[CodeSecurityResource] = UNSET
    """Exactly one member is set."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID associated with the scan."""

    status: Optional[StatusGetCodeSecurityScanResponseOrStr] = UNSET
    """The current status of the scan."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the current status of the scan."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the scan was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the scan was last updated."""

    last_commit_id: Optional[str] = Field(default=UNSET, alias="lastCommitId")
    """The identifier of the last commit that was scanned. This is only returned if the scan was successful or
    skipped."""


class GetCodeSecurityScanResponseDict(TypedDict):
    scan_id: NotRequired[str]
    resource: NotRequired[CodeSecurityResourceDict]
    account_id: NotRequired[str]
    status: NotRequired[StatusGetCodeSecurityScanResponseOrStr]
    status_reason: NotRequired[str]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    last_commit_id: NotRequired[str]
