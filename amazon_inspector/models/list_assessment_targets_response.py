from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAssessmentTargetsResponse(SdkBaseModel):
    assessment_target_arns: list[str] = Field(alias="assessmentTargetArns")
    """A list of ARNs that specifies the assessment targets that are returned by the action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When a response is generated, if there is more data to be listed, this parameter is present in the response and
    contains the value to use for the nextToken parameter in a subsequent pagination request. If there is no more data
    to be listed, this parameter is set to null."""


class ListAssessmentTargetsResponseDict(TypedDict):
    assessment_target_arns: list[str]
    next_token: NotRequired[str]
