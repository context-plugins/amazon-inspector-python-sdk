from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason(str, Enum):
    """The reason for the validation failure."""

    FAILED_TO_GENERATE_SBOM = "FAILED_TO_GENERATE_SBOM"
    OTHER = "OTHER"

    __str__ = str.__str__


ReasonOrStr: TypeAlias = Annotated[Reason | str, open_enum_validator(Reason)]
