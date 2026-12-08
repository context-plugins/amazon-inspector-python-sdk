from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Time(SdkBaseModel):
    time_of_day: str = Field(alias="timeOfDay")
    """The time of day in 24-hour format (00:00)."""

    timezone: str
    """The timezone."""


class TimeDict(TypedDict):
    time_of_day: str
    timezone: str
