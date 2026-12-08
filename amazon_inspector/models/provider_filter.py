from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProviderFilter(SdkBaseModel):
    comparison: Literal["EQUALS"] = "EQUALS"
    """The comparison operator for the provider filter."""

    value: Literal["AZURE"] = "AZURE"
    """The cloud provider value to filter by."""


class ProviderFilterDict(TypedDict):
    comparison: Literal["EQUALS"]
    value: Literal["AZURE"]
