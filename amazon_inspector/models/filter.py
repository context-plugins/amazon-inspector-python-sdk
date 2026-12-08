from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .filter_criteria import FilterCriteria, FilterCriteriaDict


class Filter(SdkBaseModel):
    arn: str
    """The Amazon Resource Number (ARN) associated with this filter."""

    owner_id: str = Field(alias="ownerId")
    """The Amazon Web Services account ID of the account that created the filter."""

    name: str
    """The name of the filter."""

    criteria: FilterCriteria
    action: str
    """The action that is to be applied to the findings that match the filter."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time this filter was created at."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The date and time the filter was last updated at."""

    description: Optional[str] = UNSET
    """A description of the filter."""

    reason: Optional[str] = UNSET
    """The reason for the filter."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags attached to the filter."""


class FilterDict(TypedDict):
    arn: str
    owner_id: str
    name: str
    criteria: FilterCriteriaDict
    action: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    description: NotRequired[str]
    reason: NotRequired[str]
    tags: NotRequired[dict[str, str]]
