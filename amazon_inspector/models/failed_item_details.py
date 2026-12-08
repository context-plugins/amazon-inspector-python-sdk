from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.failure_code import FailureCodeOrStr


class FailedItemDetails(SdkBaseModel):
    failure_code: FailureCodeOrStr = Field(alias="failureCode")
    """The status code of a failed item."""

    retryable: bool
    """Indicates whether you can immediately retry a request for this item for a specified resource."""


class FailedItemDetailsDict(TypedDict):
    failure_code: FailureCodeOrStr
    retryable: bool
