from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateResourceGroupResponse(SdkBaseModel):
    resource_group_arn: str = Field(alias="resourceGroupArn")
    """The ARN that specifies the resource group that is created."""


class CreateResourceGroupResponseDict(TypedDict):
    resource_group_arn: str
