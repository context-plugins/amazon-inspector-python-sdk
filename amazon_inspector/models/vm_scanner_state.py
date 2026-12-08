from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class VmScannerState(SdkBaseModel):
    activated: Optional[bool] = UNSET
    """Whether the VM scanner is activated."""

    activated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="activatedAt")
    """The date and time the VM scanner was activated."""

    status: Optional[str] = UNSET
    """The status of the VM scanner."""


class VmScannerStateDict(TypedDict):
    activated: NotRequired[bool]
    activated_at: NotRequired[RFC3339DateTime]
    status: NotRequired[str]
