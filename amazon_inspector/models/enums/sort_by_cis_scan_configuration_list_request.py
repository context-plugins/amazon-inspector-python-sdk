from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortByCisScanConfigurationListRequest(str, Enum):
    """The CIS scan configuration sort by order."""

    SCAN_NAME = "SCAN_NAME"
    SCAN_CONFIGURATION_ARN = "SCAN_CONFIGURATION_ARN"

    __str__ = str.__str__


SortByCisScanConfigurationListRequestOrStr: TypeAlias = Annotated[
    SortByCisScanConfigurationListRequest | str, open_enum_validator(SortByCisScanConfigurationListRequest)
]
