from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Day(str, Enum):
    SUN = "SUN"
    MON = "MON"
    TUE = "TUE"
    WED = "WED"
    THU = "THU"
    FRI = "FRI"
    SAT = "SAT"

    __str__ = str.__str__


DayOrStr: TypeAlias = Annotated[Day | str, open_enum_validator(Day)]
