from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureCode(str, Enum):
    """The status code of a failed item."""

    INVALID_ARN = "INVALID_ARN"
    DUPLICATE_ARN = "DUPLICATE_ARN"
    ITEM_DOES_NOT_EXIST = "ITEM_DOES_NOT_EXIST"
    ACCESS_DENIED = "ACCESS_DENIED"
    LIMIT_EXCEEDED = "LIMIT_EXCEEDED"
    INTERNAL_ERROR = "INTERNAL_ERROR"

    __str__ = str.__str__


FailureCodeOrStr: TypeAlias = Annotated[FailureCode | str, open_enum_validator(FailureCode)]
