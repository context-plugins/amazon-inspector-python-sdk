from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortByCisScanResultCheckListRequest(str, Enum):
    """The sort by order."""

    CHECK_ID = "CHECK_ID"
    TITLE = "TITLE"
    PLATFORM = "PLATFORM"
    FAILED_COUNTS = "FAILED_COUNTS"
    SECURITY_LEVEL = "SECURITY_LEVEL"

    __str__ = str.__str__


SortByCisScanResultCheckListRequestOrStr: TypeAlias = Annotated[
    SortByCisScanResultCheckListRequest | str, open_enum_validator(SortByCisScanResultCheckListRequest)
]
