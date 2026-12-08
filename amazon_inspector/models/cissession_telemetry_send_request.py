from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cis_session_message import CisSessionMessage, CisSessionMessageDict


class CissessionTelemetrySendRequest(SdkBaseModel):
    scan_job_id: str = Field(alias="scanJobId")
    """A unique identifier for the scan job."""

    session_token: str = Field(alias="sessionToken")
    """The unique token that identifies the CIS session."""

    messages: list[CisSessionMessage]
    """The CIS session telemetry messages."""


class CissessionTelemetrySendRequestDict(TypedDict):
    scan_job_id: str
    session_token: str
    messages: list[CisSessionMessageDict]
