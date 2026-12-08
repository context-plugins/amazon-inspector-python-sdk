from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TelemetryMetadata(SdkBaseModel):
    message_type: str = Field(alias="messageType")
    """A specific type of behavioral data that is collected by the agent."""

    count: int
    """The count of messages that the agent sends to the Amazon Inspector service."""

    data_size: Optional[int] = Field(default=UNSET, alias="dataSize")
    """The data size of messages that the agent sends to the Amazon Inspector service."""


class TelemetryMetadataDict(TypedDict):
    message_type: str
    count: int
    data_size: NotRequired[int]
