from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueCisTargetStatusReasonFilter(str, Enum):
    """The value of the CIS target status reason filter."""

    SCAN_IN_PROGRESS = "SCAN_IN_PROGRESS"
    UNSUPPORTED_OS = "UNSUPPORTED_OS"
    SSM_UNMANAGED = "SSM_UNMANAGED"

    __str__ = str.__str__


ValueCisTargetStatusReasonFilterOrStr: TypeAlias = Annotated[
    ValueCisTargetStatusReasonFilter | str, open_enum_validator(ValueCisTargetStatusReasonFilter)
]
