from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerlessFunctionMetadata(SdkBaseModel):
    serverless_function_name: Optional[str] = Field(default=UNSET, alias="serverlessFunctionName")
    """The name of the serverless function."""

    runtime: Optional[str] = UNSET
    """The runtime of the serverless function."""

    function_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="functionTags")
    """The tags associated with the serverless function."""


class ServerlessFunctionMetadataDict(TypedDict):
    serverless_function_name: NotRequired[str]
    runtime: NotRequired[str]
    function_tags: NotRequired[dict[str, str]]
