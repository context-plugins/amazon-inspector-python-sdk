from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInspector2CodesecurityApi(str, Enum):
    """The current status of the code security integration."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    DISABLING = "DISABLING"

    __str__ = str.__str__


StatusInspector2CodesecurityApiOrStr: TypeAlias = Annotated[
    StatusInspector2CodesecurityApi | str, open_enum_validator(StatusInspector2CodesecurityApi)
]
