from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecurityLevel(str, Enum):
    """The security level for the CIS scan. Security level refers to the Benchmark levels that CIS assigns to a
    profile."""

    LEVEL_1 = "LEVEL_1"
    LEVEL_2 = "LEVEL_2"

    __str__ = str.__str__


SecurityLevelOrStr: TypeAlias = Annotated[SecurityLevel | str, open_enum_validator(SecurityLevel)]
