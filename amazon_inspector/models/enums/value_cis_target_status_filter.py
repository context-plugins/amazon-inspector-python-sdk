from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueCisTargetStatusFilter(str, Enum):
    """The value of the CIS target status filter."""

    TIMED_OUT = "TIMED_OUT"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


ValueCisTargetStatusFilterOrStr: TypeAlias = Annotated[
    ValueCisTargetStatusFilter | str, open_enum_validator(ValueCisTargetStatusFilter)
]
