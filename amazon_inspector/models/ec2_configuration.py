from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2Configuration(SdkBaseModel):
    scan_mode: str = Field(alias="scanMode")
    """The scan method that is applied to the instance."""

    activate_vm_scanner: Optional[bool] = Field(default=UNSET, alias="activateVMScanner")
    """Whether to activate Amazon Inspector VM scanner for Amazon EC2 scanning."""


class Ec2ConfigurationDict(TypedDict):
    scan_mode: str
    activate_vm_scanner: NotRequired[bool]
