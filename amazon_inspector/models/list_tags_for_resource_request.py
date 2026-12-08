from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN that specifies the assessment template whose tags you want to list."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_arn: str
