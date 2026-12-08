from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_eks_workload_info import AwsEksWorkloadInfo, AwsEksWorkloadInfoDict


class AwsEksMetadataDetails(SdkBaseModel):
    namespace: Optional[str] = UNSET
    """The namespace for an Amazon EKS cluster."""

    workload_info_list: Optional[list[AwsEksWorkloadInfo]] = Field(default=UNSET, alias="workloadInfoList")
    """The list of workloads."""


class AwsEksMetadataDetailsDict(TypedDict):
    namespace: NotRequired[str]
    workload_info_list: NotRequired[list[AwsEksWorkloadInfoDict]]
