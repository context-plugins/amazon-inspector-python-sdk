from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ami_scan_mode_configuration import AmiScanModeConfiguration, AmiScanModeConfigurationDict


class AmiConfiguration(SdkBaseModel):
    last_launched_within: Optional[str] = Field(default=UNSET, alias="lastLaunchedWithin")
    """Restricts scanning to AMIs that were last launched within the specified duration."""

    created_within: Optional[str] = Field(default=UNSET, alias="createdWithin")
    """Restricts scanning to AMIs that were created within the specified duration."""

    scan_mode_configuration: AmiScanModeConfiguration = Field(alias="scanModeConfiguration")


class AmiConfigurationDict(TypedDict):
    last_launched_within: NotRequired[str]
    created_within: NotRequired[str]
    scan_mode_configuration: AmiScanModeConfigurationDict
