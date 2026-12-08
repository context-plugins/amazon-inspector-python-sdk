from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Level(str, Enum):
    """The CIS check level."""

    LEVEL_1 = "LEVEL_1"
    LEVEL_2 = "LEVEL_2"

    __str__ = str.__str__


LevelOrStr: TypeAlias = Annotated[Level | str, open_enum_validator(Level)]
