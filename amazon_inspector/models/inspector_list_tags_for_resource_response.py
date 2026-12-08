from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class InspectorListTagsForResourceResponse(SdkBaseModel):
    tags: list[TagModel]
    """A collection of key and value pairs."""


class InspectorListTagsForResourceResponseDict(TypedDict):
    tags: list[TagModelDict]
