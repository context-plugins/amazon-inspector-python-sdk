from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeRoledoesnotexistorinvalidtrustrelationship(str, Enum):
    """Code that indicates the type of error that is generated."""

    ROLE_DOES_NOT_EXIST_OR_INVALID_TRUST_RELATIONSHIP = "ROLE_DOES_NOT_EXIST_OR_INVALID_TRUST_RELATIONSHIP"
    ROLE_DOES_NOT_HAVE_CORRECT_POLICY = "ROLE_DOES_NOT_HAVE_CORRECT_POLICY"

    __str__ = str.__str__


ErrorCodeRoledoesnotexistorinvalidtrustrelationshipOrStr: TypeAlias = Annotated[
    ErrorCodeRoledoesnotexistorinvalidtrustrelationship | str,
    open_enum_validator(ErrorCodeRoledoesnotexistorinvalidtrustrelationship),
]
