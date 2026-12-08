from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventInspector2OperationsApi(str, Enum):
    """The event for which Amazon Simple Notification Service (SNS) notifications are sent."""

    ASSESSMENT_RUN_STARTED = "ASSESSMENT_RUN_STARTED"
    ASSESSMENT_RUN_COMPLETED = "ASSESSMENT_RUN_COMPLETED"
    ASSESSMENT_RUN_STATE_CHANGED = "ASSESSMENT_RUN_STATE_CHANGED"
    FINDING_REPORTED = "FINDING_REPORTED"
    OTHER = "OTHER"

    __str__ = str.__str__


EventInspector2OperationsApiOrStr: TypeAlias = Annotated[
    EventInspector2OperationsApi | str, open_enum_validator(EventInspector2OperationsApi)
]
