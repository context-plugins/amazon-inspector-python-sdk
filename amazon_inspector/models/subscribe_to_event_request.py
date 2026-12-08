from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.event_subscribe_to_event_request import EventSubscribeToEventRequestOrStr


class SubscribeToEventRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the assessment template that is used during the event for which you want to receive SNS
    notifications."""

    event: EventSubscribeToEventRequestOrStr
    """The event for which you want to receive SNS notifications."""

    topic_arn: str = Field(alias="topicArn")
    """The ARN of the SNS topic to which the SNS notifications are sent."""


class SubscribeToEventRequestDict(TypedDict):
    resource_arn: str
    event: EventSubscribeToEventRequestOrStr
    topic_arn: str
