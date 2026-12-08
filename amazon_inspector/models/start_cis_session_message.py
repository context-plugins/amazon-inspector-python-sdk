from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartCisSessionMessage(SdkBaseModel):
    session_token: str = Field(alias="sessionToken")
    """The unique token that identifies the CIS session."""


class StartCisSessionMessageDict(TypedDict):
    session_token: str
