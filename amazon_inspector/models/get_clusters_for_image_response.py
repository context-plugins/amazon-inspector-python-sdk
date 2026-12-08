from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster_information import ClusterInformation, ClusterInformationDict


class GetClustersForImageResponse(SdkBaseModel):
    cluster: list[ClusterInformation]
    """A unit of work inside of a cluster, which can include metadata about the cluster."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from a previous request used to retrieve the next page of results."""


class GetClustersForImageResponseDict(TypedDict):
    cluster: list[ClusterInformationDict]
    next_token: NotRequired[str]
