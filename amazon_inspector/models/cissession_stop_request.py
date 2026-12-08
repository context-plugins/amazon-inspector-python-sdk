from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .stop_cis_session_message import StopCisSessionMessage, StopCisSessionMessageDict


class CissessionStopRequest(SdkBaseModel):
    scan_job_id: str = Field(alias="scanJobId")
    """A unique identifier for the scan job."""

    session_token: str = Field(alias="sessionToken")
    """The unique token that identifies the CIS session."""

    message: StopCisSessionMessage


class CissessionStopRequestDict(TypedDict):
    scan_job_id: str
    session_token: str
    message: StopCisSessionMessageDict
