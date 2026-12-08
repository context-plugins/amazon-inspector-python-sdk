from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortByCisScanResultResourceListRequest(str, Enum):
    """The sort by order."""

    RESOURCE_ID = "RESOURCE_ID"
    FAILED_COUNTS = "FAILED_COUNTS"
    ACCOUNT_ID = "ACCOUNT_ID"
    PLATFORM = "PLATFORM"
    TARGET_STATUS = "TARGET_STATUS"
    TARGET_STATUS_REASON = "TARGET_STATUS_REASON"

    __str__ = str.__str__


SortByCisScanResultResourceListRequestOrStr: TypeAlias = Annotated[
    SortByCisScanResultResourceListRequest | str, open_enum_validator(SortByCisScanResultResourceListRequest)
]
