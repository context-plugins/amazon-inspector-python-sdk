from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleSetCategory(str, Enum):
    SAST = "SAST"
    IAC = "IAC"
    SCA = "SCA"

    __str__ = str.__str__


RuleSetCategoryOrStr: TypeAlias = Annotated[RuleSetCategory | str, open_enum_validator(RuleSetCategory)]
