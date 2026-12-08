from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateAssessmentTemplateResponse(SdkBaseModel):
    assessment_template_arn: str = Field(alias="assessmentTemplateArn")
    """The ARN that specifies the assessment template that is created."""


class CreateAssessmentTemplateResponseDict(TypedDict):
    assessment_template_arn: str
