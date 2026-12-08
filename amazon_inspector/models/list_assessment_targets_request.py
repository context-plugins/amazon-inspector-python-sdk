from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_target_filter import AssessmentTargetFilter, AssessmentTargetFilterDict


class ListAssessmentTargetsRequest(SdkBaseModel):
    filter: Optional[AssessmentTargetFilter] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """You can use this parameter when paginating results. Set the value of this parameter to null on your first call to
    the ListAssessmentTargets action. Subsequent calls to the action fill nextToken in the request with the value of
    NextToken from the previous response to continue listing data."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """You can use this parameter to indicate the maximum number of items you want in the response. The default value is
    10. The maximum value is 500."""


class ListAssessmentTargetsRequestDict(TypedDict):
    filter: NotRequired[AssessmentTargetFilterDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
