from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .assessment_target import AssessmentTarget, AssessmentTargetDict
from .failed_item_details import FailedItemDetails, FailedItemDetailsDict


class DescribeAssessmentTargetsResponse(SdkBaseModel):
    assessment_targets: list[AssessmentTarget] = Field(alias="assessmentTargets")
    """Information about the assessment targets."""

    failed_items: dict[str, FailedItemDetails] = Field(alias="failedItems")
    """Assessment target details that cannot be described. An error code is provided for each failed item."""


class DescribeAssessmentTargetsResponseDict(TypedDict):
    assessment_targets: list[AssessmentTargetDict]
    failed_items: dict[str, FailedItemDetailsDict]
