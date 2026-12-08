from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.state_assessment_run_state_change import StateAssessmentRunStateChangeOrStr


class AssessmentRunStateChange(SdkBaseModel):
    state_changed_at: RFC3339DateTime = Field(alias="stateChangedAt")
    """The last time the assessment run state changed."""

    state: StateAssessmentRunStateChangeOrStr
    """The assessment run state."""


class AssessmentRunStateChangeDict(TypedDict):
    state_changed_at: RFC3339DateTime
    state: StateAssessmentRunStateChangeOrStr
