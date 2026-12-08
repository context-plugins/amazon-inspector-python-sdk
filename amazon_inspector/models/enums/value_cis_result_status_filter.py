from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueCisResultStatusFilter(str, Enum):
    """The value of the CIS result status filter."""

    PASSED = "PASSED"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"

    __str__ = str.__str__


ValueCisResultStatusFilterOrStr: TypeAlias = Annotated[
    ValueCisResultStatusFilter | str, open_enum_validator(ValueCisResultStatusFilter)
]
