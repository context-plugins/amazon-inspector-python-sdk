from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.value_cis_target_status_reason_filter import ValueCisTargetStatusReasonFilterOrStr


class CisTargetStatusReasonFilter(SdkBaseModel):
    comparison: Literal["EQUALS"] = "EQUALS"
    """The comparison value of the CIS target status reason filter."""

    value: ValueCisTargetStatusReasonFilterOrStr
    """The value of the CIS target status reason filter."""


class CisTargetStatusReasonFilterDict(TypedDict):
    comparison: Literal["EQUALS"]
    value: ValueCisTargetStatusReasonFilterOrStr
