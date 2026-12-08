from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecurityLevelVariantLenxao(str, Enum):
    """The security level for the CIS scan configuration. Security level refers to the Benchmark levels that CIS assigns
    to a profile."""

    LEVEL_1 = "LEVEL_1"
    LEVEL_2 = "LEVEL_2"

    __str__ = str.__str__


SecurityLevelVariantLenxaoOrStr: TypeAlias = Annotated[
    SecurityLevelVariantLenxao | str, open_enum_validator(SecurityLevelVariantLenxao)
]
