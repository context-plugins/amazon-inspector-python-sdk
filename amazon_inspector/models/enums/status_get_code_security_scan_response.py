from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetCodeSecurityScanResponse(str, Enum):
    """The current status of the scan."""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCESSFUL = "SUCCESSFUL"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"

    __str__ = str.__str__


StatusGetCodeSecurityScanResponseOrStr: TypeAlias = Annotated[
    StatusGetCodeSecurityScanResponse | str, open_enum_validator(StatusGetCodeSecurityScanResponse)
]
