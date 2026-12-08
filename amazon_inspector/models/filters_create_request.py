from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_criteria import FilterCriteria, FilterCriteriaDict


class FiltersCreateRequest(SdkBaseModel):
    action: str
    """Defines the action that is to be applied to the findings that match the filter."""

    description: Optional[str] = UNSET
    """A description of the filter."""

    filter_criteria: FilterCriteria = Field(alias="filterCriteria")
    name: str
    """The name of the filter. Minimum length of 3. Maximum length of 64. Valid characters include alphanumeric
    characters, dot (.), underscore (_), and dash (-). Spaces are not allowed."""

    tags: Optional[dict[str, str]] = UNSET
    """A list of tags for the filter."""

    reason: Optional[str] = UNSET
    """The reason for creating the filter."""


class FiltersCreateRequestDict(TypedDict):
    action: str
    description: NotRequired[str]
    filter_criteria: FilterCriteriaDict
    name: str
    tags: NotRequired[dict[str, str]]
    reason: NotRequired[str]
