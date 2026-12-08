from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.event import EventOrStr
from .enums.sns_publish_status_code import SnsPublishStatusCodeOrStr


class AssessmentRunNotification(SdkBaseModel):
    date: RFC3339DateTime
    """The date of the notification."""

    event: EventOrStr
    """The event for which a notification is sent."""

    message: Optional[str] = UNSET
    """The message included in the notification."""

    error: bool
    """The Boolean value that specifies whether the notification represents an error."""

    sns_topic_arn: Optional[str] = Field(default=UNSET, alias="snsTopicArn")
    """The SNS topic to which the SNS notification is sent."""

    sns_publish_status_code: Optional[SnsPublishStatusCodeOrStr] = Field(default=UNSET, alias="snsPublishStatusCode")
    """The status code of the SNS notification."""


class AssessmentRunNotificationDict(TypedDict):
    date: RFC3339DateTime
    event: EventOrStr
    message: NotRequired[str]
    error: bool
    sns_topic_arn: NotRequired[str]
    sns_publish_status_code: NotRequired[SnsPublishStatusCodeOrStr]
