from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Epss(SdkBaseModel):
    score: Optional[float] = UNSET
    """The Exploit Prediction Scoring System (EPSS) score."""


class EpssDict(TypedDict):
    score: NotRequired[float]
