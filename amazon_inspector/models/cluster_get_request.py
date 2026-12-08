from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster_for_image_filter_criteria import ClusterForImageFilterCriteria, ClusterForImageFilterCriteriaDict


class ClusterGetRequest(SdkBaseModel):
    filter: ClusterForImageFilterCriteria
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to be returned in a single page of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from a previous request used to retrieve the next page of results."""


class ClusterGetRequestDict(TypedDict):
    filter: ClusterForImageFilterCriteriaDict
    max_results: NotRequired[int]
    next_token: NotRequired[str]
