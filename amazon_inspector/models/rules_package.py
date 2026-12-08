from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RulesPackage(SdkBaseModel):
    arn: str
    """The ARN of the rules package."""

    name: str
    """The name of the rules package."""

    version: str
    """The version ID of the rules package."""

    provider: str
    """The provider of the rules package."""

    description: Optional[str] = UNSET
    """The description of the rules package."""


class RulesPackageDict(TypedDict):
    arn: str
    name: str
    version: str
    provider: str
    description: NotRequired[str]
