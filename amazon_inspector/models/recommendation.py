from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Recommendation(SdkBaseModel):
    text: Optional[str] = UNSET
    """The recommended course of action to remediate the finding."""

    url: Optional[str] = Field(default=UNSET, alias="Url")
    """The URL address to the CVE remediation recommendations."""


class RecommendationDict(TypedDict):
    text: NotRequired[str]
    url: NotRequired[str]
