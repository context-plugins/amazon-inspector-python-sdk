from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CvssScoreAdjustment(SdkBaseModel):
    metric: str
    """The metric used to adjust the CVSS score."""

    reason: str
    """The reason the CVSS score has been adjustment."""


class CvssScoreAdjustmentDict(TypedDict):
    metric: str
    reason: str
