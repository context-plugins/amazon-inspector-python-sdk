from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster_metadata import ClusterMetadata, ClusterMetadataDict


class ClusterDetails(SdkBaseModel):
    last_in_use: str = Field(alias="lastInUse")
    """The last timestamp when Amazon Inspector recorded the image in use in the task or pod in the cluster."""

    running_unit_count: Optional[int] = Field(default=UNSET, alias="runningUnitCount")
    """The number of tasks or pods where an image was running on the cluster."""

    stopped_unit_count: Optional[int] = Field(default=UNSET, alias="stoppedUnitCount")
    """The number of tasks or pods where an image was stopped on the cluster in the last 24 hours."""

    cluster_metadata: ClusterMetadata = Field(alias="clusterMetadata")
    """Exactly one member is set."""


class ClusterDetailsDict(TypedDict):
    last_in_use: str
    running_unit_count: NotRequired[int]
    stopped_unit_count: NotRequired[int]
    cluster_metadata: ClusterMetadataDict
