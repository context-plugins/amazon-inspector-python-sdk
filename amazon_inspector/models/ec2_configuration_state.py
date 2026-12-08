from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_scan_mode_state import Ec2ScanModeState, Ec2ScanModeStateDict
from .vm_scanner_state import VmScannerState, VmScannerStateDict


class Ec2ConfigurationState(SdkBaseModel):
    scan_mode_state: Optional[Ec2ScanModeState] = Field(default=UNSET, alias="scanModeState")
    vm_scanner_state: Optional[VmScannerState] = Field(default=UNSET, alias="vmScannerState")


class Ec2ConfigurationStateDict(TypedDict):
    scan_mode_state: NotRequired[Ec2ScanModeStateDict]
    vm_scanner_state: NotRequired[VmScannerStateDict]
