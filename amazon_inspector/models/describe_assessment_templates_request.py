from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeAssessmentTemplatesRequest(SdkBaseModel):
    assessment_template_arns: list[str] = Field(alias="assessmentTemplateArns")


class DescribeAssessmentTemplatesRequestDict(TypedDict):
    assessment_template_arns: list[str]
