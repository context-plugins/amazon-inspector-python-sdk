from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScanStatusReason(str, Enum):
    """The reason associated with the current on-demand scan status."""

    ACCESS_DENIED = "ACCESS_DENIED"
    INTERNAL_ERROR = "INTERNAL_ERROR"
    STORAGE_LIMIT_EXCEEDED = "STORAGE_LIMIT_EXCEEDED"
    EXTRACTION_COLLECTION_TIME_LIMIT_EXCEEDED = "EXTRACTION_COLLECTION_TIME_LIMIT_EXCEEDED"
    UNSUPPORTED_OS = "UNSUPPORTED_OS"
    RESOURCE_TERMINATED = "RESOURCE_TERMINATED"

    __str__ = str.__str__


ScanStatusReasonOrStr: TypeAlias = Annotated[ScanStatusReason | str, open_enum_validator(ScanStatusReason)]
