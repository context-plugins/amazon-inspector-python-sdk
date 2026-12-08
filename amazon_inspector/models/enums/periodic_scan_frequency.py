from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PeriodicScanFrequency(str, Enum):
    """The frequency at which periodic scans are performed."""

    WEEKLY = "WEEKLY"
    MONTHLY = "MONTHLY"
    NEVER = "NEVER"

    __str__ = str.__str__


PeriodicScanFrequencyOrStr: TypeAlias = Annotated[
    PeriodicScanFrequency | str, open_enum_validator(PeriodicScanFrequency)
]
