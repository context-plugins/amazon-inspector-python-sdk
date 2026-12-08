from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentHealthCode(str, Enum):
    IDLE = "IDLE"
    RUNNING = "RUNNING"
    SHUTDOWN = "SHUTDOWN"
    UNHEALTHY = "UNHEALTHY"
    THROTTLED = "THROTTLED"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


AgentHealthCodeOrStr: TypeAlias = Annotated[AgentHealthCode | str, open_enum_validator(AgentHealthCode)]
