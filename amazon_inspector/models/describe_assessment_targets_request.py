from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeAssessmentTargetsRequest(SdkBaseModel):
    assessment_target_arns: list[str] = Field(alias="assessmentTargetArns")
    """The ARNs that specifies the assessment targets that you want to describe."""


class DescribeAssessmentTargetsRequestDict(TypedDict):
    assessment_target_arns: list[str]
