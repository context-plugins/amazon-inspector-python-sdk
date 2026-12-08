from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.level_cis_scan_result_details import LevelCisScanResultDetailsOrStr
from .enums.status_cis_scan_result_details import StatusCisScanResultDetailsOrStr


class CisScanResultDetails(SdkBaseModel):
    scan_arn: str = Field(alias="scanArn")
    """The CIS scan result details' scan ARN."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The CIS scan result details' account ID."""

    target_resource_id: Optional[str] = Field(default=UNSET, alias="targetResourceId")
    """The CIS scan result details' target resource ID."""

    platform: Optional[str] = UNSET
    """The CIS scan result details' platform."""

    status: Optional[StatusCisScanResultDetailsOrStr] = UNSET
    """The CIS scan result details' status."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The CIS scan result details' status reason."""

    check_id: Optional[str] = Field(default=UNSET, alias="checkId")
    """The CIS scan result details' check ID."""

    title: Optional[str] = UNSET
    """The CIS scan result details' title."""

    check_description: Optional[str] = Field(default=UNSET, alias="checkDescription")
    """The account ID that's associated with the CIS scan result details."""

    remediation: Optional[str] = UNSET
    """The CIS scan result details' remediation."""

    level: Optional[LevelCisScanResultDetailsOrStr] = UNSET
    """The CIS scan result details' level."""

    finding_arn: Optional[str] = Field(default=UNSET, alias="findingArn")
    """The CIS scan result details' finding ARN."""


class CisScanResultDetailsDict(TypedDict):
    scan_arn: str
    account_id: NotRequired[str]
    target_resource_id: NotRequired[str]
    platform: NotRequired[str]
    status: NotRequired[StatusCisScanResultDetailsOrStr]
    status_reason: NotRequired[str]
    check_id: NotRequired[str]
    title: NotRequired[str]
    check_description: NotRequired[str]
    remediation: NotRequired[str]
    level: NotRequired[LevelCisScanResultDetailsOrStr]
    finding_arn: NotRequired[str]
