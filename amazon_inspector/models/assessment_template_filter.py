from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .duration_range import DurationRange, DurationRangeDict


class AssessmentTemplateFilter(SdkBaseModel):
    name_pattern: Optional[str] = Field(default=UNSET, alias="namePattern")
    """For a record to match a filter, an explicit value or a string that contains a wildcard that is specified for this
    data type property must match the value of the assessmentTemplateName property of the AssessmentTemplate data
    type."""

    duration_range: Optional[DurationRange] = Field(default=UNSET, alias="durationRange")
    rules_package_arns: Optional[list[str]] = Field(default=UNSET, alias="rulesPackageArns")
    """For a record to match a filter, the values that are specified for this data type property must be contained in
    the list of values of the rulesPackageArns property of the AssessmentTemplate data type."""


class AssessmentTemplateFilterDict(TypedDict):
    name_pattern: NotRequired[str]
    duration_range: NotRequired[DurationRangeDict]
    rules_package_arns: NotRequired[list[str]]
