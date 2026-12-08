from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortOrderCisScanListRequest(str, Enum):
    """The CIS scans sort order."""

    ASC = "ASC"
    DESC = "DESC"

    __str__ = str.__str__


SortOrderCisScanListRequestOrStr: TypeAlias = Annotated[
    SortOrderCisScanListRequest | str, open_enum_validator(SortOrderCisScanListRequest)
]
