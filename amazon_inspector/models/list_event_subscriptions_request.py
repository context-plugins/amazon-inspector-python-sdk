from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListEventSubscriptionsRequest(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The ARN of the assessment template for which you want to list the existing event subscriptions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """You can use this parameter when paginating results. Set the value of this parameter to null on your first call to
    the ListEventSubscriptions action. Subsequent calls to the action fill nextToken in the request with the value of
    NextToken from the previous response to continue listing data."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """You can use this parameter to indicate the maximum number of items you want in the response. The default value is
    10. The maximum value is 500."""


class ListEventSubscriptionsRequestDict(TypedDict):
    resource_arn: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
