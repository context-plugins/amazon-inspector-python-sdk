from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetStatusReason(str, Enum):
    """The reason for the target resource."""

    SCAN_IN_PROGRESS = "SCAN_IN_PROGRESS"
    UNSUPPORTED_OS = "UNSUPPORTED_OS"
    SSM_UNMANAGED = "SSM_UNMANAGED"

    __str__ = str.__str__


TargetStatusReasonOrStr: TypeAlias = Annotated[TargetStatusReason | str, open_enum_validator(TargetStatusReason)]
