from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict
from .scope import Scope, ScopeDict


class ExclusionPreview(SdkBaseModel):
    title: str
    """The name of the exclusion preview."""

    description: str
    """The description of the exclusion preview."""

    recommendation: str
    """The recommendation for the exclusion preview."""

    scopes: list[Scope]
    """The AWS resources for which the exclusion preview pertains."""

    attributes: Optional[list[Attribute]] = UNSET
    """The system-defined attributes for the exclusion preview."""


class ExclusionPreviewDict(TypedDict):
    title: str
    description: str
    recommendation: str
    scopes: list[ScopeDict]
    attributes: NotRequired[list[AttributeDict]]
