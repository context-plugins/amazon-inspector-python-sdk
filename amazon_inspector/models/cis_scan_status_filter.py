from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.value_cis_scan_status_filter import ValueCisScanStatusFilterOrStr


class CisScanStatusFilter(SdkBaseModel):
    comparison: Literal["EQUALS"] = "EQUALS"
    """The filter comparison value."""

    value: ValueCisScanStatusFilterOrStr
    """The filter value."""


class CisScanStatusFilterDict(TypedDict):
    comparison: Literal["EQUALS"]
    value: ValueCisScanStatusFilterOrStr
