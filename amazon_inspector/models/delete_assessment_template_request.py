from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAssessmentTemplateRequest(SdkBaseModel):
    assessment_template_arn: str = Field(alias="assessmentTemplateArn")
    """The ARN that specifies the assessment template that you want to delete."""


class DeleteAssessmentTemplateRequestDict(TypedDict):
    assessment_template_arn: str
