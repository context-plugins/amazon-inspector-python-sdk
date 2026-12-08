from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssessmentRunInProgressExceptionError(SdkBaseModel):
    message: str
    """Details of the exception error."""

    assessment_run_arns: list[str] = Field(alias="assessmentRunArns")
    """The ARNs of the assessment runs that are currently in progress."""

    assessment_run_arns_truncated: bool = Field(alias="assessmentRunArnsTruncated")
    """Boolean value that indicates whether the ARN list of the assessment runs is truncated."""

    can_retry: bool = Field(alias="canRetry")
    """You can immediately retry your request."""


class AssessmentRunInProgressExceptionErrorDict(TypedDict):
    message: str
    assessment_run_arns: list[str]
    assessment_run_arns_truncated: bool
    can_retry: bool
