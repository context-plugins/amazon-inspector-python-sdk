from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .step import Step, StepDict


class NetworkPath(SdkBaseModel):
    steps: Optional[list[Step]] = UNSET
    """The details on the steps in the network path."""


class NetworkPathDict(TypedDict):
    steps: NotRequired[list[StepDict]]
