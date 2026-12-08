from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventUnsubscribeFromEventRequest(str, Enum):
    """The event for which you want to stop receiving SNS notifications."""

    ASSESSMENT_RUN_STARTED = "ASSESSMENT_RUN_STARTED"
    ASSESSMENT_RUN_COMPLETED = "ASSESSMENT_RUN_COMPLETED"
    ASSESSMENT_RUN_STATE_CHANGED = "ASSESSMENT_RUN_STATE_CHANGED"
    FINDING_REPORTED = "FINDING_REPORTED"
    OTHER = "OTHER"

    __str__ = str.__str__


EventUnsubscribeFromEventRequestOrStr: TypeAlias = Annotated[
    EventUnsubscribeFromEventRequest | str, open_enum_validator(EventUnsubscribeFromEventRequest)
]
