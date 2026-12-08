from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.value_cis_result_status_filter import ValueCisResultStatusFilterOrStr


class CisResultStatusFilter(SdkBaseModel):
    comparison: Literal["EQUALS"] = "EQUALS"
    """The comparison value of the CIS result status filter."""

    value: ValueCisResultStatusFilterOrStr
    """The value of the CIS result status filter."""


class CisResultStatusFilterDict(TypedDict):
    comparison: Literal["EQUALS"]
    value: ValueCisResultStatusFilterOrStr
