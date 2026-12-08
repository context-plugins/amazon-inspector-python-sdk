from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .ami_scan_mode_configuration import AmiScanModeConfiguration, AmiScanModeConfigurationDict


class AmiConfigurationState(SdkBaseModel):
    last_launched_within: Optional[str] = Field(default=UNSET, alias="lastLaunchedWithin")
    """Restricts scanning to AMIs that were last launched within the specified duration."""

    created_within: Optional[str] = Field(default=UNSET, alias="createdWithin")
    """Restricts scanning to AMIs that were created within the specified duration."""

    scan_mode_configuration: Optional[AmiScanModeConfiguration] = Field(default=UNSET, alias="scanModeConfiguration")
    status: Optional[str] = UNSET
    """The status of the AMI scan configuration."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time when the AMI scan configuration was last updated."""


class AmiConfigurationStateDict(TypedDict):
    last_launched_within: NotRequired[str]
    created_within: NotRequired[str]
    scan_mode_configuration: NotRequired[AmiScanModeConfigurationDict]
    status: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
