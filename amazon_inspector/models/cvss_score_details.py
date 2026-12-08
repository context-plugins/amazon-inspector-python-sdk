from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cvss_score_adjustment import CvssScoreAdjustment, CvssScoreAdjustmentDict


class CvssScoreDetails(SdkBaseModel):
    score_source: str = Field(alias="scoreSource")
    """The source for the CVSS score."""

    cvss_source: Optional[str] = Field(default=UNSET, alias="cvssSource")
    """The source of the CVSS data."""

    version: str
    """The CVSS version used in scoring."""

    score: float
    """The CVSS score."""

    scoring_vector: str = Field(alias="scoringVector")
    """The vector for the CVSS score."""

    adjustments: Optional[list[CvssScoreAdjustment]] = UNSET
    """An object that contains details about adjustment Amazon Inspector made to the CVSS score."""


class CvssScoreDetailsDict(TypedDict):
    score_source: str
    cvss_source: NotRequired[str]
    version: str
    score: float
    scoring_vector: str
    adjustments: NotRequired[list[CvssScoreAdjustmentDict]]
