from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .string_filter import StringFilter, StringFilterDict


class RepositoryAggregation(SdkBaseModel):
    repositories: Optional[list[StringFilter]] = UNSET
    """The names of repositories to aggregate findings on."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """The order to sort results by."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """The value to sort results by."""


class RepositoryAggregationDict(TypedDict):
    repositories: NotRequired[list[StringFilterDict]]
    sort_order: NotRequired[str]
    sort_by: NotRequired[str]
