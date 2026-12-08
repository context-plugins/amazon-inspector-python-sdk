from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateExclusionsPreviewRequest(SdkBaseModel):
    assessment_template_arn: str = Field(alias="assessmentTemplateArn")
    """The ARN that specifies the assessment template for which you want to create an exclusions preview."""


class CreateExclusionsPreviewRequestDict(TypedDict):
    assessment_template_arn: str
