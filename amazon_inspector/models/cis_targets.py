from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CisTargets(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The CIS target account ids."""

    target_resource_tags: Optional[dict[str, Any]] = Field(default=UNSET, alias="targetResourceTags")
    """The CIS target resource tags."""


class CisTargetsDict(TypedDict):
    account_ids: NotRequired[list[str]]
    target_resource_tags: NotRequired[dict[str, Any]]
