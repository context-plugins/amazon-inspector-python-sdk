from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DayMonthlySchedule(str, Enum):
    """The monthly schedule's day."""

    SUN = "SUN"
    MON = "MON"
    TUE = "TUE"
    WED = "WED"
    THU = "THU"
    FRI = "FRI"
    SAT = "SAT"

    __str__ = str.__str__


DayMonthlyScheduleOrStr: TypeAlias = Annotated[DayMonthlySchedule | str, open_enum_validator(DayMonthlySchedule)]
