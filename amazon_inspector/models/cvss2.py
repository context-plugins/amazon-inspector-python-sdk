from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Cvss2(SdkBaseModel):
    base_score: Optional[float] = Field(default=UNSET, alias="baseScore")
    """The CVSS v2 base score for the vulnerability."""

    scoring_vector: Optional[str] = Field(default=UNSET, alias="scoringVector")
    """The scoring vector associated with the CVSS v2 score."""


class Cvss2Dict(TypedDict):
    base_score: NotRequired[float]
    scoring_vector: NotRequired[str]
