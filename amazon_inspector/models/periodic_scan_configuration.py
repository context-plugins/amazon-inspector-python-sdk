from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.frequency import FrequencyOrStr


class PeriodicScanConfiguration(SdkBaseModel):
    frequency: Optional[FrequencyOrStr] = UNSET
    """The frequency at which periodic scans are performed (such as weekly or monthly). If you don't provide the
    frequencyExpression Amazon Inspector chooses day for the scan to run. If you provide the frequencyExpression, the
    schedule must match the specified frequency."""

    frequency_expression: Optional[str] = Field(default=UNSET, alias="frequencyExpression")
    """The schedule expression for periodic scans, in cron format."""


class PeriodicScanConfigurationDict(TypedDict):
    frequency: NotRequired[FrequencyOrStr]
    frequency_expression: NotRequired[str]
