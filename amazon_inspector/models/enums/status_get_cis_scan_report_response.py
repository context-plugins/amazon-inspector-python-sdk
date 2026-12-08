from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetCisScanReportResponse(str, Enum):
    """The status."""

    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"

    __str__ = str.__str__


StatusGetCisScanReportResponseOrStr: TypeAlias = Annotated[
    StatusGetCisScanReportResponse | str, open_enum_validator(StatusGetCisScanReportResponse)
]
