from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueCisScanStatusFilter(str, Enum):
    """The filter value."""

    FAILED = "FAILED"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"
    IN_PROGRESS = "IN_PROGRESS"

    __str__ = str.__str__


ValueCisScanStatusFilterOrStr: TypeAlias = Annotated[
    ValueCisScanStatusFilter | str, open_enum_validator(ValueCisScanStatusFilter)
]
