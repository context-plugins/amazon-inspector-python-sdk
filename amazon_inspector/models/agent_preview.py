from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.agent_health_agent_preview import AgentHealthAgentPreviewOrStr


class AgentPreview(SdkBaseModel):
    hostname: Optional[str] = UNSET
    """The hostname of the EC2 instance on which the Amazon Inspector Agent is installed."""

    agent_id: str = Field(alias="agentId")
    """The ID of the EC2 instance where the agent is installed."""

    auto_scaling_group: Optional[str] = Field(default=UNSET, alias="autoScalingGroup")
    """The Auto Scaling group for the EC2 instance where the agent is installed."""

    agent_health: Optional[AgentHealthAgentPreviewOrStr] = Field(default=UNSET, alias="agentHealth")
    """The health status of the Amazon Inspector Agent."""

    agent_version: Optional[str] = Field(default=UNSET, alias="agentVersion")
    """The version of the Amazon Inspector Agent."""

    operating_system: Optional[str] = Field(default=UNSET, alias="operatingSystem")
    """The operating system running on the EC2 instance on which the Amazon Inspector Agent is installed."""

    kernel_version: Optional[str] = Field(default=UNSET, alias="kernelVersion")
    """The kernel version of the operating system running on the EC2 instance on which the Amazon Inspector Agent is
    installed."""

    ipv4_address: Optional[str] = Field(default=UNSET, alias="ipv4Address")
    """The IP address of the EC2 instance on which the Amazon Inspector Agent is installed."""


class AgentPreviewDict(TypedDict):
    hostname: NotRequired[str]
    agent_id: str
    auto_scaling_group: NotRequired[str]
    agent_health: NotRequired[AgentHealthAgentPreviewOrStr]
    agent_version: NotRequired[str]
    operating_system: NotRequired[str]
    kernel_version: NotRequired[str]
    ipv4_address: NotRequired[str]
