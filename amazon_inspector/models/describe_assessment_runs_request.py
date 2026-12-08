from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeAssessmentRunsRequest(SdkBaseModel):
    assessment_run_arns: list[str] = Field(alias="assessmentRunArns")
    """The ARN that specifies the assessment run that you want to describe."""


class DescribeAssessmentRunsRequestDict(TypedDict):
    assessment_run_arns: list[str]
