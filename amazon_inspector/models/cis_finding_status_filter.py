from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.value import ValueOrStr


class CisFindingStatusFilter(SdkBaseModel):
    comparison: Literal["EQUALS"] = "EQUALS"
    """The comparison value of the CIS finding status filter."""

    value: ValueOrStr
    """The value of the CIS finding status filter."""


class CisFindingStatusFilterDict(TypedDict):
    comparison: Literal["EQUALS"]
    value: ValueOrStr
