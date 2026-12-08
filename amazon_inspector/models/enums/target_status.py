from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetStatus(str, Enum):
    """The status of the target resource."""

    TIMED_OUT = "TIMED_OUT"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


TargetStatusOrStr: TypeAlias = Annotated[TargetStatus | str, open_enum_validator(TargetStatus)]
