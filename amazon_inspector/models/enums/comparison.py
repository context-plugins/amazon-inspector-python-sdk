from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Comparison(str, Enum):
    """The comparison value of the CIS string filter."""

    EQUALS = "EQUALS"
    PREFIX = "PREFIX"
    NOT_EQUALS = "NOT_EQUALS"

    __str__ = str.__str__


ComparisonOrStr: TypeAlias = Annotated[Comparison | str, open_enum_validator(Comparison)]
