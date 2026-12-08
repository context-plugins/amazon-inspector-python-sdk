from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2ScanModeState(SdkBaseModel):
    scan_mode: Optional[str] = Field(default=UNSET, alias="scanMode")
    """The scan method that is applied to the instance."""

    scan_mode_status: Optional[str] = Field(default=UNSET, alias="scanModeStatus")
    """The status of the Amazon EC2 scan mode setting."""


class Ec2ScanModeStateDict(TypedDict):
    scan_mode: NotRequired[str]
    scan_mode_status: NotRequired[str]
