from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecr_rescan_duration_state import EcrRescanDurationState, EcrRescanDurationStateDict


class EcrConfigurationState(SdkBaseModel):
    rescan_duration_state: Optional[EcrRescanDurationState] = Field(default=UNSET, alias="rescanDurationState")


class EcrConfigurationStateDict(TypedDict):
    rescan_duration_state: NotRequired[EcrRescanDurationStateDict]
