from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecurityLevelCisScanConfiguration(str, Enum):
    """The CIS scan configuration's security level."""

    LEVEL_1 = "LEVEL_1"
    LEVEL_2 = "LEVEL_2"

    __str__ = str.__str__


SecurityLevelCisScanConfigurationOrStr: TypeAlias = Annotated[
    SecurityLevelCisScanConfiguration | str, open_enum_validator(SecurityLevelCisScanConfiguration)
]
