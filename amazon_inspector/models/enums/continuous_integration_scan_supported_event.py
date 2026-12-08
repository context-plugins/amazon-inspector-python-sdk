from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContinuousIntegrationScanSupportedEvent(str, Enum):
    PULL_REQUEST = "PULL_REQUEST"
    PUSH = "PUSH"

    __str__ = str.__str__


ContinuousIntegrationScanSupportedEventOrStr: TypeAlias = Annotated[
    ContinuousIntegrationScanSupportedEvent | str, open_enum_validator(ContinuousIntegrationScanSupportedEvent)
]
