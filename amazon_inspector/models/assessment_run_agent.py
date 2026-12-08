from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.agent_health_assessment_run_agent import AgentHealthAssessmentRunAgentOrStr
from .enums.agent_health_code_assessment_run_agent import AgentHealthCodeAssessmentRunAgentOrStr
from .telemetry_metadata import TelemetryMetadata, TelemetryMetadataDict


class AssessmentRunAgent(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """The AWS account of the EC2 instance where the agent is installed."""

    assessment_run_arn: str = Field(alias="assessmentRunArn")
    """The ARN of the assessment run that is associated with the agent."""

    agent_health: AgentHealthAssessmentRunAgentOrStr = Field(alias="agentHealth")
    """The current health state of the agent."""

    agent_health_code: AgentHealthCodeAssessmentRunAgentOrStr = Field(alias="agentHealthCode")
    """The detailed health state of the agent."""

    agent_health_details: Optional[str] = Field(default=UNSET, alias="agentHealthDetails")
    """The description for the agent health code."""

    auto_scaling_group: Optional[str] = Field(default=UNSET, alias="autoScalingGroup")
    """The Auto Scaling group of the EC2 instance that is specified by the agent ID."""

    telemetry_metadata: list[TelemetryMetadata] = Field(alias="telemetryMetadata")
    """The Amazon Inspector application data metrics that are collected by the agent."""


class AssessmentRunAgentDict(TypedDict):
    agent_id: str
    assessment_run_arn: str
    agent_health: AgentHealthAssessmentRunAgentOrStr
    agent_health_code: AgentHealthCodeAssessmentRunAgentOrStr
    agent_health_details: NotRequired[str]
    auto_scaling_group: NotRequired[str]
    telemetry_metadata: list[TelemetryMetadataDict]
