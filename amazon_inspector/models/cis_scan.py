from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_targets import CisTargets, CisTargetsDict
from .enums.security_level import SecurityLevelOrStr
from .enums.status import StatusOrStr


class CisScan(SdkBaseModel):
    scan_arn: str = Field(alias="scanArn")
    """The CIS scan's ARN."""

    scan_configuration_arn: str = Field(alias="scanConfigurationArn")
    """The CIS scan's configuration ARN."""

    status: Optional[StatusOrStr] = UNSET
    """The CIS scan's status."""

    scan_name: Optional[str] = Field(default=UNSET, alias="scanName")
    """The the name of the scan configuration that's associated with this scan."""

    scan_date: Optional[str] = Field(default=UNSET, alias="scanDate")
    """The CIS scan's date."""

    failed_checks: Optional[int] = Field(default=UNSET, alias="failedChecks")
    """The CIS scan's failed checks."""

    total_checks: Optional[int] = Field(default=UNSET, alias="totalChecks")
    """The CIS scan's total checks."""

    targets: Optional[CisTargets] = UNSET
    scheduled_by: Optional[str] = Field(default=UNSET, alias="scheduledBy")
    """The account or organization that schedules the CIS scan."""

    security_level: Optional[SecurityLevelOrStr] = Field(default=UNSET, alias="securityLevel")
    """The security level for the CIS scan. Security level refers to the Benchmark levels that CIS assigns to a
    profile."""


class CisScanDict(TypedDict):
    scan_arn: str
    scan_configuration_arn: str
    status: NotRequired[StatusOrStr]
    scan_name: NotRequired[str]
    scan_date: NotRequired[str]
    failed_checks: NotRequired[int]
    total_checks: NotRequired[int]
    targets: NotRequired[CisTargetsDict]
    scheduled_by: NotRequired[str]
    security_level: NotRequired[SecurityLevelOrStr]
