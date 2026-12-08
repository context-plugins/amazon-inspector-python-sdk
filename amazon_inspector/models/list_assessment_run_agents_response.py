from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_run_agent import AssessmentRunAgent, AssessmentRunAgentDict


class ListAssessmentRunAgentsResponse(SdkBaseModel):
    assessment_run_agents: list[AssessmentRunAgent] = Field(alias="assessmentRunAgents")
    """A list of ARNs that specifies the agents returned by the action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When a response is generated, if there is more data to be listed, this parameter is present in the response and
    contains the value to use for the nextToken parameter in a subsequent pagination request. If there is no more data
    to be listed, this parameter is set to null."""


class ListAssessmentRunAgentsResponseDict(TypedDict):
    assessment_run_agents: list[AssessmentRunAgentDict]
    next_token: NotRequired[str]
