from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartAssessmentRunResponse(SdkBaseModel):
    assessment_run_arn: str = Field(alias="assessmentRunArn")
    """The ARN of the assessment run that has been started."""


class StartAssessmentRunResponseDict(TypedDict):
    assessment_run_arn: str
