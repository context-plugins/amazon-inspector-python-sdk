from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_criteria import FilterCriteria, FilterCriteriaDict


class FiltersUpdateRequest(SdkBaseModel):
    action: Optional[str] = UNSET
    """Specifies the action that is to be applied to the findings that match the filter."""

    description: Optional[str] = UNSET
    """A description of the filter."""

    filter_criteria: Optional[FilterCriteria] = Field(default=UNSET, alias="filterCriteria")
    name: Optional[str] = UNSET
    """The name of the filter."""

    filter_arn: str = Field(alias="filterArn")
    """The Amazon Resource Number (ARN) of the filter to update."""

    reason: Optional[str] = UNSET
    """The reason the filter was updated."""


class FiltersUpdateRequestDict(TypedDict):
    action: NotRequired[str]
    description: NotRequired[str]
    filter_criteria: NotRequired[FilterCriteriaDict]
    name: NotRequired[str]
    filter_arn: str
    reason: NotRequired[str]
