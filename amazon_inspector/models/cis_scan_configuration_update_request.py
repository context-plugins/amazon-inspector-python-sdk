from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.security_level_variant_lenxao import SecurityLevelVariantLenxaoOrStr
from .schedule import Schedule, ScheduleDict
from .update_cis_targets import UpdateCisTargets, UpdateCisTargetsDict


class CisScanConfigurationUpdateRequest(SdkBaseModel):
    scan_configuration_arn: str = Field(alias="scanConfigurationArn")
    """The CIS scan configuration ARN."""

    scan_name: Optional[str] = Field(default=UNSET, alias="scanName")
    """The scan name for the CIS scan configuration."""

    security_level: Optional[SecurityLevelVariantLenxaoOrStr] = Field(default=UNSET, alias="securityLevel")
    """The security level for the CIS scan configuration. Security level refers to the Benchmark levels that CIS assigns
    to a profile."""

    schedule: Optional[Schedule] = UNSET
    """Exactly one member is set."""

    targets: Optional[UpdateCisTargets] = UNSET


class CisScanConfigurationUpdateRequestDict(TypedDict):
    scan_configuration_arn: str
    scan_name: NotRequired[str]
    security_level: NotRequired[SecurityLevelVariantLenxaoOrStr]
    schedule: NotRequired[ScheduleDict]
    targets: NotRequired[UpdateCisTargetsDict]
