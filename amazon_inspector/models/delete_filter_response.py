from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFilterResponse(SdkBaseModel):
    arn: str
    """The Amazon Resource Number (ARN) of the filter that has been deleted."""


class DeleteFilterResponseDict(TypedDict):
    arn: str
