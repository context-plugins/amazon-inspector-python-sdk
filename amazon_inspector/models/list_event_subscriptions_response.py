from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscription import Subscription, SubscriptionDict


class ListEventSubscriptionsResponse(SdkBaseModel):
    subscriptions: list[Subscription]
    """Details of the returned event subscriptions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When a response is generated, if there is more data to be listed, this parameter is present in the response and
    contains the value to use for the nextToken parameter in a subsequent pagination request. If there is no more data
    to be listed, this parameter is set to null."""


class ListEventSubscriptionsResponseDict(TypedDict):
    subscriptions: list[SubscriptionDict]
    next_token: NotRequired[str]
