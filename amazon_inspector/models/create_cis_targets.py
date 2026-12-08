from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateCisTargets(SdkBaseModel):
    account_ids: list[str] = Field(alias="accountIds")
    """The CIS target account ids."""

    target_resource_tags: dict[str, Any] = Field(alias="targetResourceTags")
    """The CIS target resource tags."""


class CreateCisTargetsDict(TypedDict):
    account_ids: list[str]
    target_resource_tags: dict[str, Any]
