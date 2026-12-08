from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_targets import CisTargets, CisTargetsDict
from .enums.security_level_cis_scan_configuration import SecurityLevelCisScanConfigurationOrStr
from .schedule import Schedule, ScheduleDict


class CisScanConfiguration(SdkBaseModel):
    scan_configuration_arn: str = Field(alias="scanConfigurationArn")
    """The CIS scan configuration's scan configuration ARN."""

    owner_id: Optional[str] = Field(default=UNSET, alias="ownerId")
    """The CIS scan configuration's owner ID."""

    scan_name: Optional[str] = Field(default=UNSET, alias="scanName")
    """The name of the CIS scan configuration."""

    security_level: Optional[SecurityLevelCisScanConfigurationOrStr] = Field(default=UNSET, alias="securityLevel")
    """The CIS scan configuration's security level."""

    schedule: Optional[Schedule] = UNSET
    """Exactly one member is set."""

    targets: Optional[CisTargets] = UNSET
    tags: Optional[dict[str, str]] = UNSET
    """The CIS scan configuration's tags."""


class CisScanConfigurationDict(TypedDict):
    scan_configuration_arn: str
    owner_id: NotRequired[str]
    scan_name: NotRequired[str]
    security_level: NotRequired[SecurityLevelCisScanConfigurationOrStr]
    schedule: NotRequired[ScheduleDict]
    targets: NotRequired[CisTargetsDict]
    tags: NotRequired[dict[str, str]]
