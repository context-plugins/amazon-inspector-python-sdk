from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster_details import ClusterDetails, ClusterDetailsDict


class ClusterInformation(SdkBaseModel):
    cluster_arn: str = Field(alias="clusterArn")
    """The cluster ARN."""

    cluster_details: Optional[list[ClusterDetails]] = Field(default=UNSET, alias="clusterDetails")
    """Details about the cluster."""


class ClusterInformationDict(TypedDict):
    cluster_arn: str
    cluster_details: NotRequired[list[ClusterDetailsDict]]
