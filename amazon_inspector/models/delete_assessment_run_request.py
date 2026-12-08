from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAssessmentRunRequest(SdkBaseModel):
    assessment_run_arn: str = Field(alias="assessmentRunArn")
    """The ARN that specifies the assessment run that you want to delete."""


class DeleteAssessmentRunRequestDict(TypedDict):
    assessment_run_arn: str
