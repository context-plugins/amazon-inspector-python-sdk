from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CodeSnippetError(SdkBaseModel):
    finding_arn: str = Field(alias="findingArn")
    """The ARN of the finding that a code snippet couldn't be retrieved for."""

    error_code: str = Field(alias="errorCode")
    """The error code for the error that prevented a code snippet from being retrieved."""

    error_message: str = Field(alias="errorMessage")
    """The error message received when Amazon Inspector failed to retrieve a code snippet."""


class CodeSnippetErrorDict(TypedDict):
    finding_arn: str
    error_code: str
    error_message: str
