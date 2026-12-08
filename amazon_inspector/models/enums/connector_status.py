from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectorStatus(str, Enum):
    """The health status of the connector."""

    CONNECTED = "CONNECTED"
    DEGRADED = "DEGRADED"
    FAILED_TO_CONNECT = "FAILED_TO_CONNECT"
    PENDING_AUTHORIZATION = "PENDING_AUTHORIZATION"
    PENDING_CONFIGURATION = "PENDING_CONFIGURATION"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


ConnectorStatusOrStr: TypeAlias = Annotated[ConnectorStatus | str, open_enum_validator(ConnectorStatus)]
