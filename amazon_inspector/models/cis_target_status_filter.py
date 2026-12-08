from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.value_cis_target_status_filter import ValueCisTargetStatusFilterOrStr


class CisTargetStatusFilter(SdkBaseModel):
    comparison: Literal["EQUALS"] = "EQUALS"
    """The comparison value of the CIS target status filter."""

    value: ValueCisTargetStatusFilterOrStr
    """The value of the CIS target status filter."""


class CisTargetStatusFilterDict(TypedDict):
    comparison: Literal["EQUALS"]
    value: ValueCisTargetStatusFilterOrStr
