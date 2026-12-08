from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .time import Time, TimeDict


class DailySchedule(SdkBaseModel):
    start_time: Time = Field(alias="startTime")


class DailyScheduleDict(TypedDict):
    start_time: TimeDict
