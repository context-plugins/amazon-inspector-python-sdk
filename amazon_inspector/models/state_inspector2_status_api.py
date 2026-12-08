from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StateInspector2StatusApi(SdkBaseModel):
    status: str
    """The status of Amazon Inspector for the account."""

    error_code: str = Field(alias="errorCode")
    """The error code explaining why the account failed to enable Amazon Inspector."""

    error_message: str = Field(alias="errorMessage")
    """The error message received when the account failed to enable Amazon Inspector."""


class StateInspector2StatusApiDict(TypedDict):
    status: str
    error_code: str
    error_message: str
