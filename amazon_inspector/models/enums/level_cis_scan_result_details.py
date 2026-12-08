from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LevelCisScanResultDetails(str, Enum):
    """The CIS scan result details' level."""

    LEVEL_1 = "LEVEL_1"
    LEVEL_2 = "LEVEL_2"

    __str__ = str.__str__


LevelCisScanResultDetailsOrStr: TypeAlias = Annotated[
    LevelCisScanResultDetails | str, open_enum_validator(LevelCisScanResultDetails)
]
