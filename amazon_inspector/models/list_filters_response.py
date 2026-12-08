from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ListFiltersResponse(SdkBaseModel):
    filters: list[Filter]
    """Contains details on the filters associated with your account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous
    request to continue listing results after the first page."""


class ListFiltersResponseDict(TypedDict):
    filters: list[FilterDict]
    next_token: NotRequired[str]
