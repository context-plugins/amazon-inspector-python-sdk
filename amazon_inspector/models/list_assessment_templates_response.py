from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAssessmentTemplatesResponse(SdkBaseModel):
    assessment_template_arns: list[str] = Field(alias="assessmentTemplateArns")
    """A list of ARNs that specifies the assessment templates returned by the action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When a response is generated, if there is more data to be listed, this parameter is present in the response and
    contains the value to use for the nextToken parameter in a subsequent pagination request. If there is no more data
    to be listed, this parameter is set to null."""


class ListAssessmentTemplatesResponseDict(TypedDict):
    assessment_template_arns: list[str]
    next_token: NotRequired[str]
