from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Value(str, Enum):
    """The value of the CIS finding status filter."""

    PASSED = "PASSED"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"

    __str__ = str.__str__


ValueOrStr: TypeAlias = Annotated[Value | str, open_enum_validator(Value)]
