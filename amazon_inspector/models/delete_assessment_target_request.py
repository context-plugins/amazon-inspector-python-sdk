from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAssessmentTargetRequest(SdkBaseModel):
    assessment_target_arn: str = Field(alias="assessmentTargetArn")
    """The ARN that specifies the assessment target that you want to delete."""


class DeleteAssessmentTargetRequestDict(TypedDict):
    assessment_target_arn: str
