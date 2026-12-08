from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .assessment_run import AssessmentRun, AssessmentRunDict
from .failed_item_details import FailedItemDetails, FailedItemDetailsDict


class DescribeAssessmentRunsResponse(SdkBaseModel):
    assessment_runs: list[AssessmentRun] = Field(alias="assessmentRuns")
    """Information about the assessment run."""

    failed_items: dict[str, FailedItemDetails] = Field(alias="failedItems")
    """Assessment run details that cannot be described. An error code is provided for each failed item."""


class DescribeAssessmentRunsResponseDict(TypedDict):
    assessment_runs: list[AssessmentRunDict]
    failed_items: dict[str, FailedItemDetailsDict]
