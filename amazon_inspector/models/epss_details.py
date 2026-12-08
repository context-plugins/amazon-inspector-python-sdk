from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EpssDetails(SdkBaseModel):
    score: Optional[float] = UNSET
    """The EPSS score."""


class EpssDetailsDict(TypedDict):
    score: NotRequired[float]
