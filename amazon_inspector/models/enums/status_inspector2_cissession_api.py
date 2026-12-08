from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInspector2CissessionApi(str, Enum):
    """The status of the CIS session message."""

    FAILED = "FAILED"
    PASSED = "PASSED"
    NOT_EVALUATED = "NOT_EVALUATED"
    INFORMATIONAL = "INFORMATIONAL"
    UNKNOWN = "UNKNOWN"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusInspector2CissessionApiOrStr: TypeAlias = Annotated[
    StatusInspector2CissessionApi | str, open_enum_validator(StatusInspector2CissessionApi)
]
