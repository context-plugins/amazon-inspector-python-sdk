from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CvssScore(SdkBaseModel):
    base_score: float = Field(alias="baseScore")
    """The base CVSS score used for the finding."""

    scoring_vector: str = Field(alias="scoringVector")
    """The vector string of the CVSS score."""

    version: str
    """The version of CVSS used for the score."""

    source: str
    """The source of the CVSS score."""


class CvssScoreDict(TypedDict):
    base_score: float
    scoring_vector: str
    version: str
    source: str
