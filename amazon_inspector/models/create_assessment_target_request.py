from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateAssessmentTargetRequest(SdkBaseModel):
    assessment_target_name: str = Field(alias="assessmentTargetName")
    """The user-defined name that identifies the assessment target that you want to create. The name must be unique
    within the AWS account."""

    resource_group_arn: Optional[str] = Field(default=UNSET, alias="resourceGroupArn")
    """The ARN that specifies the resource group that is used to create the assessment target. If resourceGroupArn is
    not specified, all EC2 instances in the current AWS account and region are included in the assessment target."""


class CreateAssessmentTargetRequestDict(TypedDict):
    assessment_target_name: str
    resource_group_arn: NotRequired[str]
