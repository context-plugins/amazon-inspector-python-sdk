from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListExclusionsRequest(SdkBaseModel):
    assessment_run_arn: str = Field(alias="assessmentRunArn")
    """The ARN of the assessment run that generated the exclusions that you want to list."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """You can use this parameter when paginating results. Set the value of this parameter to null on your first call to
    the ListExclusionsRequest action. Subsequent calls to the action fill nextToken in the request with the value of
    nextToken from the previous response to continue listing data."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """You can use this parameter to indicate the maximum number of items you want in the response. The default value is
    100. The maximum value is 500."""


class ListExclusionsRequestDict(TypedDict):
    assessment_run_arn: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
