from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .duration_range import DurationRange, DurationRangeDict
from .enums.state_assessment_run_filter import StateAssessmentRunFilterOrStr
from .timestamp_range import TimestampRange, TimestampRangeDict


class AssessmentRunFilter(SdkBaseModel):
    name_pattern: Optional[str] = Field(default=UNSET, alias="namePattern")
    """For a record to match a filter, an explicit value or a string containing a wildcard that is specified for this
    data type property must match the value of the assessmentRunName property of the AssessmentRun data type."""

    states: Optional[list[StateAssessmentRunFilterOrStr]] = UNSET
    """For a record to match a filter, one of the values specified for this data type property must be the exact match
    of the value of the assessmentRunState property of the AssessmentRun data type."""

    duration_range: Optional[DurationRange] = Field(default=UNSET, alias="durationRange")
    rules_package_arns: Optional[list[str]] = Field(default=UNSET, alias="rulesPackageArns")
    """For a record to match a filter, the value that is specified for this data type property must be contained in the
    list of values of the rulesPackages property of the AssessmentRun data type."""

    start_time_range: Optional[TimestampRange] = Field(default=UNSET, alias="startTimeRange")
    completion_time_range: Optional[TimestampRange] = Field(default=UNSET, alias="completionTimeRange")
    state_change_time_range: Optional[TimestampRange] = Field(default=UNSET, alias="stateChangeTimeRange")


class AssessmentRunFilterDict(TypedDict):
    name_pattern: NotRequired[str]
    states: NotRequired[list[StateAssessmentRunFilterOrStr]]
    duration_range: NotRequired[DurationRangeDict]
    rules_package_arns: NotRequired[list[str]]
    start_time_range: NotRequired[TimestampRangeDict]
    completion_time_range: NotRequired[TimestampRangeDict]
    state_change_time_range: NotRequired[TimestampRangeDict]
