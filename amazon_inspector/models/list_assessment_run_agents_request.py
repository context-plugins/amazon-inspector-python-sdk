from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_filter import AgentFilter, AgentFilterDict


class ListAssessmentRunAgentsRequest(SdkBaseModel):
    assessment_run_arn: str = Field(alias="assessmentRunArn")
    """The ARN that specifies the assessment run whose agents you want to list."""

    filter: Optional[AgentFilter] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """You can use this parameter when paginating results. Set the value of this parameter to null on your first call to
    the ListAssessmentRunAgents action. Subsequent calls to the action fill nextToken in the request with the value of
    NextToken from the previous response to continue listing data."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """You can use this parameter to indicate the maximum number of items that you want in the response. The default
    value is 10. The maximum value is 500."""


class ListAssessmentRunAgentsRequestDict(TypedDict):
    assessment_run_arn: str
    filter: NotRequired[AgentFilterDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
