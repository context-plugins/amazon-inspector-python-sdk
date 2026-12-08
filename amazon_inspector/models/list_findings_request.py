from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_filter import FindingFilter, FindingFilterDict


class ListFindingsRequest(SdkBaseModel):
    assessment_run_arns: Optional[list[str]] = Field(default=UNSET, alias="assessmentRunArns")
    """The ARNs of the assessment runs that generate the findings that you want to list."""

    filter: Optional[FindingFilter] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """You can use this parameter when paginating results. Set the value of this parameter to null on your first call to
    the ListFindings action. Subsequent calls to the action fill nextToken in the request with the value of NextToken
    from the previous response to continue listing data."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """You can use this parameter to indicate the maximum number of items you want in the response. The default value is
    10. The maximum value is 500."""


class ListFindingsRequestDict(TypedDict):
    assessment_run_arns: NotRequired[list[str]]
    filter: NotRequired[FindingFilterDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
