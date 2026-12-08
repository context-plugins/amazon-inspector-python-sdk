from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_ecs_metadata_details import AwsEcsMetadataDetails, AwsEcsMetadataDetailsDict
from .aws_eks_metadata_details import AwsEksMetadataDetails, AwsEksMetadataDetailsDict


class ClusterMetadata(SdkBaseModel):
    """Exactly one member is set."""

    aws_ecs_metadata_details: Optional[AwsEcsMetadataDetails] = Field(default=UNSET, alias="awsEcsMetadataDetails")
    aws_eks_metadata_details: Optional[AwsEksMetadataDetails] = Field(default=UNSET, alias="awsEksMetadataDetails")


class ClusterMetadataDict(TypedDict):
    aws_ecs_metadata_details: NotRequired[AwsEcsMetadataDetailsDict]
    aws_eks_metadata_details: NotRequired[AwsEksMetadataDetailsDict]
