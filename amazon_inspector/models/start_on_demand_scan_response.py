from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartOnDemandScanResponse(SdkBaseModel):
    scan_id: str = Field(alias="scanId")
    """The unique identifier assigned to the on-demand scan that was started."""


class StartOnDemandScanResponseDict(TypedDict):
    scan_id: str
