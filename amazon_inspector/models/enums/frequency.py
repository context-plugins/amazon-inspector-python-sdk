from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Frequency(str, Enum):
    """The frequency at which periodic scans are performed (such as weekly or monthly). If you don't provide the
    frequencyExpression Amazon Inspector chooses day for the scan to run. If you provide the frequencyExpression, the
    schedule must match the specified frequency."""

    WEEKLY = "WEEKLY"
    MONTHLY = "MONTHLY"
    NEVER = "NEVER"

    __str__ = str.__str__


FrequencyOrStr: TypeAlias = Annotated[Frequency | str, open_enum_validator(Frequency)]
