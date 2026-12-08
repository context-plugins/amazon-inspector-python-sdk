from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartAssessmentRunRequest(SdkBaseModel):
    assessment_template_arn: str = Field(alias="assessmentTemplateArn")
    """The ARN of the assessment template of the assessment run that you want to start."""

    assessment_run_name: Optional[str] = Field(default=UNSET, alias="assessmentRunName")
    """You can specify the name for the assessment run. The name must be unique for the assessment template whose ARN is
    used to start the assessment run."""


class StartAssessmentRunRequestDict(TypedDict):
    assessment_template_arn: str
    assessment_run_name: NotRequired[str]
