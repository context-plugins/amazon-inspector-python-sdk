from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FreeTrialInfo(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of scan covered by the Amazon Inspector free trail."""

    start: str
    """The date and time that the Amazon Inspector free trail started for a given account."""

    end: str
    """The date and time that the Amazon Inspector free trail ends for a given account."""

    status: str
    """The order to sort results by."""

    cloud_provider: Optional[str] = Field(default=UNSET, alias="cloudProvider")
    """The cloud provider associated with the free trial information."""


class FreeTrialInfoDict(TypedDict):
    type_: str
    start: str
    end: str
    status: str
    cloud_provider: NotRequired[str]
