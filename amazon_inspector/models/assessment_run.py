from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .assessment_run_notification import AssessmentRunNotification, AssessmentRunNotificationDict
from .assessment_run_state_change import AssessmentRunStateChange, AssessmentRunStateChangeDict
from .attribute import Attribute, AttributeDict
from .enums.state import StateOrStr


class AssessmentRun(SdkBaseModel):
    arn: str
    """The ARN of the assessment run."""

    name: str
    """The auto-generated name for the assessment run."""

    assessment_template_arn: str = Field(alias="assessmentTemplateArn")
    """The ARN of the assessment template that is associated with the assessment run."""

    state: StateOrStr
    """The state of the assessment run."""

    duration_in_seconds: int = Field(alias="durationInSeconds")
    """The duration of the assessment run."""

    rules_package_arns: list[str] = Field(alias="rulesPackageArns")
    """The rules packages selected for the assessment run."""

    user_attributes_for_findings: list[Attribute] = Field(alias="userAttributesForFindings")
    """The user-defined attributes that are assigned to every generated finding."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time when StartAssessmentRun was called."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The time when StartAssessmentRun was called."""

    completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completedAt")
    """The assessment run completion time that corresponds to the rules packages evaluation completion time or
    failure."""

    state_changed_at: RFC3339DateTime = Field(alias="stateChangedAt")
    """The last time when the assessment run's state changed."""

    data_collected: bool = Field(alias="dataCollected")
    """A Boolean value (true or false) that specifies whether the process of collecting data from the agents is
    completed."""

    state_changes: list[AssessmentRunStateChange] = Field(alias="stateChanges")
    """A list of the assessment run state changes."""

    notifications: list[AssessmentRunNotification]
    """A list of notifications for the event subscriptions. A notification about a particular generated finding is added
    to this list only once."""

    finding_counts: dict[str, int] = Field(alias="findingCounts")
    """Provides a total count of generated findings per severity."""


class AssessmentRunDict(TypedDict):
    arn: str
    name: str
    assessment_template_arn: str
    state: StateOrStr
    duration_in_seconds: int
    rules_package_arns: list[str]
    user_attributes_for_findings: list[AttributeDict]
    created_at: RFC3339DateTime
    started_at: NotRequired[RFC3339DateTime]
    completed_at: NotRequired[RFC3339DateTime]
    state_changed_at: RFC3339DateTime
    data_collected: bool
    state_changes: list[AssessmentRunStateChangeDict]
    notifications: list[AssessmentRunNotificationDict]
    finding_counts: dict[str, int]
