from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AssessmentTarget(SdkBaseModel):
    arn: str
    """The ARN that specifies the Amazon Inspector assessment target."""

    name: str
    """The name of the Amazon Inspector assessment target."""

    resource_group_arn: Optional[str] = Field(default=UNSET, alias="resourceGroupArn")
    """The ARN that specifies the resource group that is associated with the assessment target."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the assessment target is created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which UpdateAssessmentTarget is called."""


class AssessmentTargetDict(TypedDict):
    arn: str
    name: str
    resource_group_arn: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
