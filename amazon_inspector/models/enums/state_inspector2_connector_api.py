from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateInspector2ConnectorApi(str, Enum):
    """The current state of the scope configuration."""

    ACTIVE = "ACTIVE"
    PENDING = "PENDING"
    ERROR = "ERROR"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StateInspector2ConnectorApiOrStr: TypeAlias = Annotated[
    StateInspector2ConnectorApi | str, open_enum_validator(StateInspector2ConnectorApi)
]
