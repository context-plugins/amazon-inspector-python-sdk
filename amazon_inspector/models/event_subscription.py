from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.event_inspector2_operations_api import EventInspector2OperationsApiOrStr


class EventSubscription(SdkBaseModel):
    event: EventInspector2OperationsApiOrStr
    """The event for which Amazon Simple Notification Service (SNS) notifications are sent."""

    subscribed_at: RFC3339DateTime = Field(alias="subscribedAt")
    """The time at which SubscribeToEvent is called."""


class EventSubscriptionDict(TypedDict):
    event: EventInspector2OperationsApiOrStr
    subscribed_at: RFC3339DateTime
