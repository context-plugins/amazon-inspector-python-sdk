from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateAssessmentTargetRequest(SdkBaseModel):
    assessment_target_arn: str = Field(alias="assessmentTargetArn")
    """The ARN of the assessment target that you want to update."""

    assessment_target_name: str = Field(alias="assessmentTargetName")
    """The name of the assessment target that you want to update."""

    resource_group_arn: Optional[str] = Field(default=UNSET, alias="resourceGroupArn")
    """The ARN of the resource group that is used to specify the new resource group to associate with the assessment
    target."""


class UpdateAssessmentTargetRequestDict(TypedDict):
    assessment_target_arn: str
    assessment_target_name: str
    resource_group_arn: NotRequired[str]
