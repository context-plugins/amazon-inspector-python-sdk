from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateFilterResponse(SdkBaseModel):
    arn: str
    """The Amazon Resource Number (ARN) of the successfully created filter."""


class CreateFilterResponseDict(TypedDict):
    arn: str
