from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.error_code_roledoesnotexistorinvalidtrustrelationship import (
    ErrorCodeRoledoesnotexistorinvalidtrustrelationshipOrStr,
)


class InvalidCrossAccountRoleExceptionError(SdkBaseModel):
    message: str
    """Details of the exception error."""

    error_code: ErrorCodeRoledoesnotexistorinvalidtrustrelationshipOrStr = Field(alias="errorCode")
    """Code that indicates the type of error that is generated."""

    can_retry: bool = Field(alias="canRetry")
    """You can immediately retry your request."""


class InvalidCrossAccountRoleExceptionErrorDict(TypedDict):
    message: str
    error_code: ErrorCodeRoledoesnotexistorinvalidtrustrelationshipOrStr
    can_retry: bool
