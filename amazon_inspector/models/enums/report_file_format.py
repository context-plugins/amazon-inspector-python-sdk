from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReportFileFormat(str, Enum):
    """Specifies the file format (html or pdf) of the assessment report that you want to generate."""

    HTML = "HTML"
    PDF = "PDF"

    __str__ = str.__str__


ReportFileFormatOrStr: TypeAlias = Annotated[ReportFileFormat | str, open_enum_validator(ReportFileFormat)]
