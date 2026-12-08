from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCisScanResultDetails(str, Enum):
    """The CIS scan result details' status."""

    PASSED = "PASSED"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"

    __str__ = str.__str__


StatusCisScanResultDetailsOrStr: TypeAlias = Annotated[
    StatusCisScanResultDetails | str, open_enum_validator(StatusCisScanResultDetails)
]
