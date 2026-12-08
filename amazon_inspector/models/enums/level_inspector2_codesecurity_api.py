from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LevelInspector2CodesecurityApi(str, Enum):
    """The security level for the scan configuration."""

    ORGANIZATION = "ORGANIZATION"
    ACCOUNT = "ACCOUNT"

    __str__ = str.__str__


LevelInspector2CodesecurityApiOrStr: TypeAlias = Annotated[
    LevelInspector2CodesecurityApi | str, open_enum_validator(LevelInspector2CodesecurityApi)
]
