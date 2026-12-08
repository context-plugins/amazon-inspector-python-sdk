from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FiltersDeleteRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Number (ARN) of the filter to be deleted."""


class FiltersDeleteRequestDict(TypedDict):
    arn: str
