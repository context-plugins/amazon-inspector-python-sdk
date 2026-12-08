from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.day_monthly_schedule import DayMonthlyScheduleOrStr
from .time import Time, TimeDict


class MonthlySchedule(SdkBaseModel):
    start_time: Time = Field(alias="startTime")
    day: DayMonthlyScheduleOrStr
    """The monthly schedule's day."""


class MonthlyScheduleDict(TypedDict):
    start_time: TimeDict
    day: DayMonthlyScheduleOrStr
