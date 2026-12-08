from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssessmentTargetFilter(SdkBaseModel):
    assessment_target_name_pattern: Optional[str] = Field(default=UNSET, alias="assessmentTargetNamePattern")
    """For a record to match a filter, an explicit value or a string that contains a wildcard that is specified for this
    data type property must match the value of the assessmentTargetName property of the AssessmentTarget data type."""


class AssessmentTargetFilterDict(TypedDict):
    assessment_target_name_pattern: NotRequired[str]
