from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.agent_health import AgentHealthOrStr
from .enums.agent_health_code import AgentHealthCodeOrStr


class AgentFilter(SdkBaseModel):
    agent_healths: list[AgentHealthOrStr] = Field(alias="agentHealths")
    """The current health state of the agent. Values can be set to HEALTHY or UNHEALTHY."""

    agent_health_codes: list[AgentHealthCodeOrStr] = Field(alias="agentHealthCodes")
    """The detailed health state of the agent. Values can be set to IDLE, RUNNING, SHUTDOWN, UNHEALTHY, THROTTLED, and
    UNKNOWN."""


class AgentFilterDict(TypedDict):
    agent_healths: list[AgentHealthOrStr]
    agent_health_codes: list[AgentHealthCodeOrStr]
