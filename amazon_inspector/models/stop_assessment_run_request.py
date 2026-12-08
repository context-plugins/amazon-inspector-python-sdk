from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stop_action import StopActionOrStr


class StopAssessmentRunRequest(SdkBaseModel):
    assessment_run_arn: str = Field(alias="assessmentRunArn")
    """The ARN of the assessment run that you want to stop."""

    stop_action: Optional[StopActionOrStr] = Field(default=UNSET, alias="stopAction")
    """An input option that can be set to either START_EVALUATION or SKIP_EVALUATION. START_EVALUATION (the default
    value), stops the AWS agent from collecting data and begins the results evaluation and the findings generation
    process. SKIP_EVALUATION cancels the assessment run immediately, after which no findings are generated."""


class StopAssessmentRunRequestDict(TypedDict):
    assessment_run_arn: str
    stop_action: NotRequired[StopActionOrStr]
