from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortOrderCisScanConfigurationListRequest(str, Enum):
    """The CIS scan configuration sort order order."""

    ASC = "ASC"
    DESC = "DESC"

    __str__ = str.__str__


SortOrderCisScanConfigurationListRequestOrStr: TypeAlias = Annotated[
    SortOrderCisScanConfigurationListRequest | str, open_enum_validator(SortOrderCisScanConfigurationListRequest)
]
