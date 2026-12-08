from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .start_cis_session_message import StartCisSessionMessage, StartCisSessionMessageDict


class CissessionStartRequest(SdkBaseModel):
    scan_job_id: str = Field(alias="scanJobId")
    """A unique identifier for the scan job."""

    message: StartCisSessionMessage


class CissessionStartRequestDict(TypedDict):
    scan_job_id: str
    message: StartCisSessionMessageDict
