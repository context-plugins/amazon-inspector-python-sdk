from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInspector2OperationsApi(str, Enum):
    """Specifies the status of the request to generate an assessment report."""

    WORK_IN_PROGRESS = "WORK_IN_PROGRESS"
    FAILED = "FAILED"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


StatusInspector2OperationsApiOrStr: TypeAlias = Annotated[
    StatusInspector2OperationsApi | str, open_enum_validator(StatusInspector2OperationsApi)
]
