from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.day import DayOrStr
from .time import Time, TimeDict


class WeeklySchedule(SdkBaseModel):
    start_time: Time = Field(alias="startTime")
    days: list[DayOrStr]
    """The weekly schedule's days."""


class WeeklyScheduleDict(TypedDict):
    start_time: TimeDict
    days: list[DayOrStr]
