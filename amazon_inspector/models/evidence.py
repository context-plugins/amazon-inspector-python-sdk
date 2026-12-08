from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Evidence(SdkBaseModel):
    evidence_rule: Optional[str] = Field(default=UNSET, alias="evidenceRule")
    """The evidence rule."""

    evidence_detail: Optional[str] = Field(default=UNSET, alias="evidenceDetail")
    """The evidence details."""

    severity: Optional[str] = UNSET
    """The evidence severity."""


class EvidenceDict(TypedDict):
    evidence_rule: NotRequired[str]
    evidence_detail: NotRequired[str]
    severity: NotRequired[str]
