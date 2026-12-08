from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attribute import Attribute, AttributeDict


class AssessmentTemplate(SdkBaseModel):
    arn: str
    """The ARN of the assessment template."""

    name: str
    """The name of the assessment template."""

    assessment_target_arn: str = Field(alias="assessmentTargetArn")
    """The ARN of the assessment target that corresponds to this assessment template."""

    duration_in_seconds: int = Field(alias="durationInSeconds")
    """The duration in seconds specified for this assessment template. The default value is 3600 seconds (one hour). The
    maximum value is 86400 seconds (one day)."""

    rules_package_arns: list[str] = Field(alias="rulesPackageArns")
    """The rules packages that are specified for this assessment template."""

    user_attributes_for_findings: list[Attribute] = Field(alias="userAttributesForFindings")
    """The user-defined attributes that are assigned to every generated finding from the assessment run that uses this
    assessment template."""

    last_assessment_run_arn: Optional[str] = Field(default=UNSET, alias="lastAssessmentRunArn")
    """The Amazon Resource Name (ARN) of the most recent assessment run associated with this assessment template. This
    value exists only when the value of assessmentRunCount is greaterpa than zero."""

    assessment_run_count: int = Field(alias="assessmentRunCount")
    """The number of existing assessment runs associated with this assessment template. This value can be zero or a
    positive integer."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the assessment template is created."""


class AssessmentTemplateDict(TypedDict):
    arn: str
    name: str
    assessment_target_arn: str
    duration_in_seconds: int
    rules_package_arns: list[str]
    user_attributes_for_findings: list[AttributeDict]
    last_assessment_run_arn: NotRequired[str]
    assessment_run_count: int
    created_at: RFC3339DateTime
