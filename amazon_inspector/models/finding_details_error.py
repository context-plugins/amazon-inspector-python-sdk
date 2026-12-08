from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FindingDetailsError(SdkBaseModel):
    finding_arn: str = Field(alias="findingArn")
    """The finding ARN that returned an error."""

    error_code: str = Field(alias="errorCode")
    """The error code."""

    error_message: str = Field(alias="errorMessage")
    """The error message."""


class FindingDetailsErrorDict(TypedDict):
    finding_arn: str
    error_code: str
    error_message: str
