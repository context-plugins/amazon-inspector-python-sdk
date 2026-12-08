from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Key(str, Enum):
    """The type of the scope."""

    INSTANCE_ID = "INSTANCE_ID"
    RULES_PACKAGE_ARN = "RULES_PACKAGE_ARN"

    __str__ = str.__str__


KeyOrStr: TypeAlias = Annotated[Key | str, open_enum_validator(Key)]
