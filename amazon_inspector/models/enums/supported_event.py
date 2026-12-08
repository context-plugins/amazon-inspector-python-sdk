from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedEvent(str, Enum):
    PULL_REQUEST = "PULL_REQUEST"
    PUSH = "PUSH"

    __str__ = str.__str__


SupportedEventOrStr: TypeAlias = Annotated[SupportedEvent | str, open_enum_validator(SupportedEvent)]
