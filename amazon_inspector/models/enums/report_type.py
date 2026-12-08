from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReportType(str, Enum):
    """Specifies the type of the assessment report that you want to generate. There are two types of assessment reports:
    a finding report and a full report. For more information, see Assessment Reports."""

    FINDING = "FINDING"
    FULL = "FULL"

    __str__ = str.__str__


ReportTypeOrStr: TypeAlias = Annotated[ReportType | str, open_enum_validator(ReportType)]
