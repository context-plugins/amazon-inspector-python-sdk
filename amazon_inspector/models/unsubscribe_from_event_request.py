from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.event_unsubscribe_from_event_request import EventUnsubscribeFromEventRequestOrStr


class UnsubscribeFromEventRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the assessment template that is used during the event for which you want to stop receiving SNS
    notifications."""

    event: EventUnsubscribeFromEventRequestOrStr
    """The event for which you want to stop receiving SNS notifications."""

    topic_arn: str = Field(alias="topicArn")
    """The ARN of the SNS topic to which SNS notifications are sent."""


class UnsubscribeFromEventRequestDict(TypedDict):
    resource_arn: str
    event: EventUnsubscribeFromEventRequestOrStr
    topic_arn: str
