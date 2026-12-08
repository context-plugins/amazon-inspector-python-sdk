from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedEventInspector2CoverageApi(str, Enum):
    """The repository event that triggers continuous integration scans for the project."""

    PULL_REQUEST = "PULL_REQUEST"
    PUSH = "PUSH"

    __str__ = str.__str__


SupportedEventInspector2CoverageApiOrStr: TypeAlias = Annotated[
    SupportedEventInspector2CoverageApi | str, open_enum_validator(SupportedEventInspector2CoverageApi)
]
