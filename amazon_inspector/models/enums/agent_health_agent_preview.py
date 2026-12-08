from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentHealthAgentPreview(str, Enum):
    """The health status of the Amazon Inspector Agent."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


AgentHealthAgentPreviewOrStr: TypeAlias = Annotated[
    AgentHealthAgentPreview | str, open_enum_validator(AgentHealthAgentPreview)
]
