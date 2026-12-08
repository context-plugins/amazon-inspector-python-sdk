from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentHealthCodeAssessmentRunAgent(str, Enum):
    """The detailed health state of the agent."""

    IDLE = "IDLE"
    RUNNING = "RUNNING"
    SHUTDOWN = "SHUTDOWN"
    UNHEALTHY = "UNHEALTHY"
    THROTTLED = "THROTTLED"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


AgentHealthCodeAssessmentRunAgentOrStr: TypeAlias = Annotated[
    AgentHealthCodeAssessmentRunAgent | str, open_enum_validator(AgentHealthCodeAssessmentRunAgent)
]
