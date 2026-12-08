from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueCisSecurityLevelFilter(str, Enum):
    """The CIS security filter value."""

    LEVEL_1 = "LEVEL_1"
    LEVEL_2 = "LEVEL_2"

    __str__ = str.__str__


ValueCisSecurityLevelFilterOrStr: TypeAlias = Annotated[
    ValueCisSecurityLevelFilter | str, open_enum_validator(ValueCisSecurityLevelFilter)
]
