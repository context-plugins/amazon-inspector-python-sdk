from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectorContainerImageScanConfiguration(SdkBaseModel):
    push_duration: Optional[str] = Field(default=UNSET, alias="pushDuration")
    """The amount of time after a container image is pushed to a repository during which Amazon Inspector continues to
    rescan the image for vulnerabilities. Valid values are LIFETIME, DAYS_3, DAYS_7, DAYS_14, DAYS_30, DAYS_60, DAYS_90,
    and DAYS_180."""

    pull_duration: Optional[str] = Field(default=UNSET, alias="pullDuration")
    """The amount of time after a container image is last pulled from a repository during which Amazon Inspector
    continues to rescan the image for vulnerabilities. Valid values are DAYS_3, DAYS_7, DAYS_14, DAYS_30, DAYS_60,
    DAYS_90, and DAYS_180."""


class ConnectorContainerImageScanConfigurationDict(TypedDict):
    push_duration: NotRequired[str]
    pull_duration: NotRequired[str]
