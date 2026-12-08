from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Cvss4(SdkBaseModel):
    base_score: Optional[float] = Field(default=UNSET, alias="baseScore")
    """The base CVSS v4 score for the vulnerability finding, which rates the severity of the vulnerability on a scale
    from 0 to 10."""

    scoring_vector: Optional[str] = Field(default=UNSET, alias="scoringVector")
    """The CVSS v4 scoring vector, which contains the metrics and measurements that were used to calculate the base
    score."""


class Cvss4Dict(TypedDict):
    base_score: NotRequired[float]
    scoring_vector: NotRequired[str]
