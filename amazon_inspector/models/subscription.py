from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .event_subscription import EventSubscription, EventSubscriptionDict


class Subscription(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the assessment template that is used during the event for which the SNS notification is sent."""

    topic_arn: str = Field(alias="topicArn")
    """The ARN of the Amazon Simple Notification Service (SNS) topic to which the SNS notifications are sent."""

    event_subscriptions: list[EventSubscription] = Field(alias="eventSubscriptions")
    """The list of existing event subscriptions."""


class SubscriptionDict(TypedDict):
    resource_arn: str
    topic_arn: str
    event_subscriptions: list[EventSubscriptionDict]
