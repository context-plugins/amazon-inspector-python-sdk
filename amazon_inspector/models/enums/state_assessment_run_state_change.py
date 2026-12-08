from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAssessmentRunStateChange(str, Enum):
    """The assessment run state."""

    CREATED = "CREATED"
    START_DATA_COLLECTION_PENDING = "START_DATA_COLLECTION_PENDING"
    START_DATA_COLLECTION_IN_PROGRESS = "START_DATA_COLLECTION_IN_PROGRESS"
    COLLECTING_DATA = "COLLECTING_DATA"
    STOP_DATA_COLLECTION_PENDING = "STOP_DATA_COLLECTION_PENDING"
    DATA_COLLECTED = "DATA_COLLECTED"
    START_EVALUATING_RULES_PENDING = "START_EVALUATING_RULES_PENDING"
    EVALUATING_RULES = "EVALUATING_RULES"
    FAILED = "FAILED"
    ERROR = "ERROR"
    COMPLETED = "COMPLETED"
    COMPLETED_WITH_ERRORS = "COMPLETED_WITH_ERRORS"
    CANCELED = "CANCELED"

    __str__ = str.__str__


StateAssessmentRunStateChangeOrStr: TypeAlias = Annotated[
    StateAssessmentRunStateChange | str, open_enum_validator(StateAssessmentRunStateChange)
]
