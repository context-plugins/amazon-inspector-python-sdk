from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class SetTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the assessment template that you want to set tags to."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs that you want to set to the assessment template."""


class SetTagsForResourceRequestDict(TypedDict):
    resource_arn: str
    tags: NotRequired[list[TagModelDict]]
