from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .string_filter import StringFilter, StringFilterDict


class CodeRepositoryAggregation(SdkBaseModel):
    project_names: Optional[list[StringFilter]] = Field(default=UNSET, alias="projectNames")
    """The project names to include in the aggregation results."""

    provider_types: Optional[list[StringFilter]] = Field(default=UNSET, alias="providerTypes")
    """The repository provider types to include in the aggregation results."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """The order to sort results by (ascending or descending) in the code repository aggregation."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """The value to sort results by in the code repository aggregation."""

    resource_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="resourceIds")
    """The resource IDs to include in the aggregation results."""


class CodeRepositoryAggregationDict(TypedDict):
    project_names: NotRequired[list[StringFilterDict]]
    provider_types: NotRequired[list[StringFilterDict]]
    sort_order: NotRequired[str]
    sort_by: NotRequired[str]
    resource_ids: NotRequired[list[StringFilterDict]]
