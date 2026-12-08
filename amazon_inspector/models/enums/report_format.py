from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReportFormat(str, Enum):
    """The format of the report. Valid values are PDF and CSV. If no value is specified, the report format defaults to
    PDF."""

    PDF = "PDF"
    CSV = "CSV"

    __str__ = str.__str__


ReportFormatOrStr: TypeAlias = Annotated[ReportFormat | str, open_enum_validator(ReportFormat)]
