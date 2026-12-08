from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputFormat(str, Enum):
    """The output format for the vulnerability report."""

    CYCLONE_DX_1_5 = "CYCLONE_DX_1_5"
    INSPECTOR = "INSPECTOR"
    INSPECTOR_ALT = "INSPECTOR_ALT"

    __str__ = str.__str__


OutputFormatOrStr: TypeAlias = Annotated[OutputFormat | str, open_enum_validator(OutputFormat)]
