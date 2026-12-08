from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EcrConfiguration(SdkBaseModel):
    rescan_duration: str = Field(alias="rescanDuration")
    """The rescan duration configured for image push date."""

    pull_date_rescan_duration: Optional[str] = Field(default=UNSET, alias="pullDateRescanDuration")
    """The rescan duration configured for image pull date."""

    pull_date_rescan_mode: Optional[str] = Field(default=UNSET, alias="pullDateRescanMode")
    """The pull date for the re-scan mode."""


class EcrConfigurationDict(TypedDict):
    rescan_duration: str
    pull_date_rescan_duration: NotRequired[str]
    pull_date_rescan_mode: NotRequired[str]
