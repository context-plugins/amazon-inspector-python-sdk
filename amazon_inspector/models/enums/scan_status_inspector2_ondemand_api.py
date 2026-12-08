from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanStatusInspector2OndemandApi(str, Enum):
    """The current status of the on-demand scan."""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCESSFUL = "SUCCESSFUL"
    FAILED = "FAILED"

    __str__ = str.__str__


ScanStatusInspector2OndemandApiOrStr: TypeAlias = Annotated[
    ScanStatusInspector2OndemandApi | str, open_enum_validator(ScanStatusInspector2OndemandApi)
]
