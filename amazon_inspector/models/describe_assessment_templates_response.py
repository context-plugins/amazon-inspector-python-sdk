from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .assessment_template import AssessmentTemplate, AssessmentTemplateDict
from .failed_item_details import FailedItemDetails, FailedItemDetailsDict


class DescribeAssessmentTemplatesResponse(SdkBaseModel):
    assessment_templates: list[AssessmentTemplate] = Field(alias="assessmentTemplates")
    """Information about the assessment templates."""

    failed_items: dict[str, FailedItemDetails] = Field(alias="failedItems")
    """Assessment template details that cannot be described. An error code is provided for each failed item."""


class DescribeAssessmentTemplatesResponseDict(TypedDict):
    assessment_templates: list[AssessmentTemplateDict]
    failed_items: dict[str, FailedItemDetailsDict]
