from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LambdaFunctionMetadata(SdkBaseModel):
    function_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="functionTags")
    """The resource tags on an Amazon Web Services Lambda function."""

    layers: Optional[list[str]] = UNSET
    """The layers for an Amazon Web Services Lambda function. A Lambda function can have up to five layers."""

    function_name: Optional[str] = Field(default=UNSET, alias="functionName")
    """The name of a function."""

    runtime: Optional[str] = UNSET
    """An Amazon Web Services Lambda function's runtime."""


class LambdaFunctionMetadataDict(TypedDict):
    function_tags: NotRequired[dict[str, str]]
    layers: NotRequired[list[str]]
    function_name: NotRequired[str]
    runtime: NotRequired[str]
