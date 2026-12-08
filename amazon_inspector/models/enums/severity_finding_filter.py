from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SeverityFindingFilter(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    INFORMATIONAL = "Informational"
    UNDEFINED = "Undefined"

    __str__ = str.__str__


SeverityFindingFilterOrStr: TypeAlias = Annotated[
    SeverityFindingFilter | str, open_enum_validator(SeverityFindingFilter)
]
