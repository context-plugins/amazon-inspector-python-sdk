from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .covered_resource import CoveredResource, CoveredResourceDict


class ListCoverageResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous
    request to continue listing results after the first page."""

    covered_resources: Optional[list[CoveredResource]] = Field(default=UNSET, alias="coveredResources")
    """An object that contains details on the covered resources in your environment."""


class ListCoverageResponseDict(TypedDict):
    next_token: NotRequired[str]
    covered_resources: NotRequired[list[CoveredResourceDict]]
