from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DetailLevel(str, Enum):
    """The detail applied to the CIS scan."""

    ORGANIZATION = "ORGANIZATION"
    MEMBER = "MEMBER"

    __str__ = str.__str__


DetailLevelOrStr: TypeAlias = Annotated[DetailLevel | str, open_enum_validator(DetailLevel)]
