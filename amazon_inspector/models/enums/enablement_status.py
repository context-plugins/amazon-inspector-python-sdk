from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnablementStatus(str, Enum):
    """The enablement status of the connector, which indicates whether the connector is active and scanning
    resources."""

    ENABLED = "ENABLED"
    PENDING_ENABLEMENT = "PENDING_ENABLEMENT"
    FAILED_TO_ENABLE = "FAILED_TO_ENABLE"
    PENDING_UPDATE = "PENDING_UPDATE"
    FAILED_TO_UPDATE = "FAILED_TO_UPDATE"
    PENDING_DELETION = "PENDING_DELETION"
    DELETED = "DELETED"
    FAILED_TO_DELETE = "FAILED_TO_DELETE"

    __str__ = str.__str__


EnablementStatusOrStr: TypeAlias = Annotated[EnablementStatus | str, open_enum_validator(EnablementStatus)]
