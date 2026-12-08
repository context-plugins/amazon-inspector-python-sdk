from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_cis_targets import CreateCisTargets, CreateCisTargetsDict
from .enums.security_level_variant_lenxao import SecurityLevelVariantLenxaoOrStr
from .schedule import Schedule, ScheduleDict


class CisScanConfigurationCreateRequest(SdkBaseModel):
    scan_name: str = Field(alias="scanName")
    """The scan name for the CIS scan configuration."""

    security_level: SecurityLevelVariantLenxaoOrStr = Field(alias="securityLevel")
    """The security level for the CIS scan configuration. Security level refers to the Benchmark levels that CIS assigns
    to a profile."""

    schedule: Schedule
    """Exactly one member is set."""

    targets: CreateCisTargets
    tags: Optional[dict[str, str]] = UNSET
    """The tags for the CIS scan configuration."""


class CisScanConfigurationCreateRequestDict(TypedDict):
    scan_name: str
    security_level: SecurityLevelVariantLenxaoOrStr
    schedule: ScheduleDict
    targets: CreateCisTargetsDict
    tags: NotRequired[dict[str, str]]
