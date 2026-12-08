from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_run_filter import AssessmentRunFilter, AssessmentRunFilterDict


class ListAssessmentRunsRequest(SdkBaseModel):
    assessment_template_arns: Optional[list[str]] = Field(default=UNSET, alias="assessmentTemplateArns")
    """The ARNs that specify the assessment templates whose assessment runs you want to list."""

    filter: Optional[AssessmentRunFilter] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """You can use this parameter when paginating results. Set the value of this parameter to null on your first call to
    the ListAssessmentRuns action. Subsequent calls to the action fill nextToken in the request with the value of
    NextToken from the previous response to continue listing data."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """You can use this parameter to indicate the maximum number of items that you want in the response. The default
    value is 10. The maximum value is 500."""


class ListAssessmentRunsRequestDict(TypedDict):
    assessment_template_arns: NotRequired[list[str]]
    filter: NotRequired[AssessmentRunFilterDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
