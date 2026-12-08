from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connector_status import ConnectorStatusOrStr


class ConnectorHealth(SdkBaseModel):
    connector_status: ConnectorStatusOrStr = Field(alias="connectorStatus")
    """The health status of the connector."""

    last_checked_at: str = Field(alias="lastCheckedAt")
    """The date and time when the connector health was last checked."""

    message: Optional[str] = UNSET
    """A message providing additional details about the connector health status."""


class ConnectorHealthDict(TypedDict):
    connector_status: ConnectorStatusOrStr
    last_checked_at: str
    message: NotRequired[str]
