from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SortCriteria(SdkBaseModel):
    field: str
    """The finding detail field by which results are sorted."""

    sort_order: str = Field(alias="sortOrder")
    """The order by which findings are sorted."""


class SortCriteriaDict(TypedDict):
    field: str
    sort_order: str
