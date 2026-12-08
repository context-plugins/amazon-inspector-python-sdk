from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_platform import ComputePlatform, ComputePlatformDict
from .enums.status_stop_cis_session_message import StatusStopCisSessionMessageOrStr
from .stop_cis_message_progress import StopCisMessageProgress, StopCisMessageProgressDict


class StopCisSessionMessage(SdkBaseModel):
    status: StatusStopCisSessionMessageOrStr
    """The status of the message."""

    reason: Optional[str] = UNSET
    """The reason for the message."""

    progress: StopCisMessageProgress
    compute_platform: Optional[ComputePlatform] = Field(default=UNSET, alias="computePlatform")
    benchmark_version: Optional[str] = Field(default=UNSET, alias="benchmarkVersion")
    """The message benchmark version."""

    benchmark_profile: Optional[str] = Field(default=UNSET, alias="benchmarkProfile")
    """The message benchmark profile."""


class StopCisSessionMessageDict(TypedDict):
    status: StatusStopCisSessionMessageOrStr
    reason: NotRequired[str]
    progress: StopCisMessageProgressDict
    compute_platform: NotRequired[ComputePlatformDict]
    benchmark_version: NotRequired[str]
    benchmark_profile: NotRequired[str]
