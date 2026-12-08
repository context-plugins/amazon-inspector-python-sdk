from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CisaData(SdkBaseModel):
    date_added: Optional[RFC3339DateTime] = Field(default=UNSET, alias="dateAdded")
    """The date and time CISA added this vulnerability to their catalogue."""

    date_due: Optional[RFC3339DateTime] = Field(default=UNSET, alias="dateDue")
    """The date and time CISA expects a fix to have been provided vulnerability."""

    action: Optional[str] = UNSET
    """The remediation action recommended by CISA for this vulnerability."""


class CisaDataDict(TypedDict):
    date_added: NotRequired[RFC3339DateTime]
    date_due: NotRequired[RFC3339DateTime]
    action: NotRequired[str]
