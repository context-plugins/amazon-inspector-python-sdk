from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AwsEksWorkloadInfo(SdkBaseModel):
    name: str
    """The name of the workload."""

    type_: str = Field(alias="type")
    """The workload type."""


class AwsEksWorkloadInfoDict(TypedDict):
    name: str
    type_: str
