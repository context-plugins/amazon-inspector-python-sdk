from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateAssessmentTargetResponse(SdkBaseModel):
    assessment_target_arn: str = Field(alias="assessmentTargetArn")
    """The ARN that specifies the assessment target that is created."""


class CreateAssessmentTargetResponseDict(TypedDict):
    assessment_target_arn: str
