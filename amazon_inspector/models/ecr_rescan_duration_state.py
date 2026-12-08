from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class EcrRescanDurationState(SdkBaseModel):
    rescan_duration: Optional[str] = Field(default=UNSET, alias="rescanDuration")
    """The rescan duration configured for image push date."""

    status: Optional[str] = UNSET
    """The status of changes to the ECR automated re-scan duration."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """A timestamp representing when the last time the ECR scan duration setting was changed."""

    pull_date_rescan_duration: Optional[str] = Field(default=UNSET, alias="pullDateRescanDuration")
    """The rescan duration configured for image pull date."""

    pull_date_rescan_mode: Optional[str] = Field(default=UNSET, alias="pullDateRescanMode")
    """The pull date for the re-scan mode."""


class EcrRescanDurationStateDict(TypedDict):
    rescan_duration: NotRequired[str]
    status: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    pull_date_rescan_duration: NotRequired[str]
    pull_date_rescan_mode: NotRequired[str]
