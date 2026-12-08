from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scan_status_inspector2_ondemand_api import ScanStatusInspector2OndemandApiOrStr
from .enums.scan_status_reason import ScanStatusReasonOrStr


class GetOnDemandScanStatusResponse(SdkBaseModel):
    scan_id: str = Field(alias="scanId")
    """The unique identifier of the on-demand scan."""

    resource_id: str = Field(alias="resourceId")
    """The ID of the resource that was scanned."""

    resource_type: Literal["AMI"] = Field(default="AMI", alias="resourceType")
    """The type of the resource that was scanned."""

    scan_status: ScanStatusInspector2OndemandApiOrStr = Field(alias="scanStatus")
    """The current status of the on-demand scan."""

    scan_status_reason: Optional[ScanStatusReasonOrStr] = Field(default=UNSET, alias="scanStatusReason")
    """The reason associated with the current on-demand scan status."""

    started_at: str = Field(alias="startedAt")
    """The date and time, in ISO 8601 format, when the on-demand scan started."""

    completed_at: Optional[str] = Field(default=UNSET, alias="completedAt")
    """The date and time, in ISO 8601 format, when the on-demand scan completed. This field is absent if the scan has
    not completed."""


class GetOnDemandScanStatusResponseDict(TypedDict):
    scan_id: str
    resource_id: str
    resource_type: Literal["AMI"]
    scan_status: ScanStatusInspector2OndemandApiOrStr
    scan_status_reason: NotRequired[ScanStatusReasonOrStr]
    started_at: str
    completed_at: NotRequired[str]
