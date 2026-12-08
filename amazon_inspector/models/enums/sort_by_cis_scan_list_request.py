from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortByCisScanListRequest(str, Enum):
    """The CIS scans sort by order."""

    STATUS = "STATUS"
    SCHEDULED_BY = "SCHEDULED_BY"
    SCAN_START_DATE = "SCAN_START_DATE"
    FAILED_CHECKS = "FAILED_CHECKS"

    __str__ = str.__str__


SortByCisScanListRequestOrStr: TypeAlias = Annotated[
    SortByCisScanListRequest | str, open_enum_validator(SortByCisScanListRequest)
]
