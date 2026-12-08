from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgentAlreadyRunningAssessment(SdkBaseModel):
    agent_id: str = Field(alias="agentId")
    """ID of the agent that is running on an EC2 instance that is already participating in another started assessment
    run."""

    assessment_run_arn: str = Field(alias="assessmentRunArn")
    """The ARN of the assessment run that has already been started."""


class AgentAlreadyRunningAssessmentDict(TypedDict):
    agent_id: str
    assessment_run_arn: str
