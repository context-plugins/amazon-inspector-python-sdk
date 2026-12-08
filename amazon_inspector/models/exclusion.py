from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict
from .scope import Scope, ScopeDict


class Exclusion(SdkBaseModel):
    arn: str
    """The ARN that specifies the exclusion."""

    title: str
    """The name of the exclusion."""

    description: str
    """The description of the exclusion."""

    recommendation: str
    """The recommendation for the exclusion."""

    scopes: list[Scope]
    """The AWS resources for which the exclusion pertains."""

    attributes: Optional[list[Attribute]] = UNSET
    """The system-defined attributes for the exclusion."""


class ExclusionDict(TypedDict):
    arn: str
    title: str
    description: str
    recommendation: str
    scopes: list[ScopeDict]
    attributes: NotRequired[list[AttributeDict]]
