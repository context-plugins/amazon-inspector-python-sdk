from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daily_schedule import DailySchedule, DailyScheduleDict
from .monthly_schedule import MonthlySchedule, MonthlyScheduleDict
from .weekly_schedule import WeeklySchedule, WeeklyScheduleDict


class Schedule(SdkBaseModel):
    """Exactly one member is set."""

    one_time: Optional[dict[str, Any]] = Field(default=UNSET, alias="oneTime")
    daily: Optional[DailySchedule] = UNSET
    weekly: Optional[WeeklySchedule] = UNSET
    monthly: Optional[MonthlySchedule] = UNSET


class ScheduleDict(TypedDict):
    one_time: NotRequired[dict[str, Any]]
    daily: NotRequired[DailyScheduleDict]
    weekly: NotRequired[WeeklyScheduleDict]
    monthly: NotRequired[MonthlyScheduleDict]
