from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentHealthAssessmentRunAgent(str, Enum):
    """The current health state of the agent."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


AgentHealthAssessmentRunAgentOrStr: TypeAlias = Annotated[
    AgentHealthAssessmentRunAgent | str, open_enum_validator(AgentHealthAssessmentRunAgent)
]
