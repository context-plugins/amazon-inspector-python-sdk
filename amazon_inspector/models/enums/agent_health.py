from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentHealth(str, Enum):
    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


AgentHealthOrStr: TypeAlias = Annotated[AgentHealth | str, open_enum_validator(AgentHealth)]
