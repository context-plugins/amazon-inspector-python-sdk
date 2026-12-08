from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recommendation import Recommendation, RecommendationDict


class Remediation(SdkBaseModel):
    recommendation: Optional[Recommendation] = UNSET


class RemediationDict(TypedDict):
    recommendation: NotRequired[RecommendationDict]
