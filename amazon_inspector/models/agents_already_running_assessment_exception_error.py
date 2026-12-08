from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_already_running_assessment import AgentAlreadyRunningAssessment, AgentAlreadyRunningAssessmentDict


class AgentsAlreadyRunningAssessmentExceptionError(SdkBaseModel):
    message: str
    """Details of the exception error."""

    agents: list[AgentAlreadyRunningAssessment]
    agents_truncated: bool = Field(alias="agentsTruncated")
    can_retry: bool = Field(alias="canRetry")
    """You can immediately retry your request."""


class AgentsAlreadyRunningAssessmentExceptionErrorDict(TypedDict):
    message: str
    agents: list[AgentAlreadyRunningAssessmentDict]
    agents_truncated: bool
    can_retry: bool
