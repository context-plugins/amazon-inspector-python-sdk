from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateFilterResponse(SdkBaseModel):
    arn: str
    """The Amazon Resource Number (ARN) of the successfully updated filter."""


class UpdateFilterResponseDict(TypedDict):
    arn: str
