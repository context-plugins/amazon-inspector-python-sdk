from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_scan_result_details import CisScanResultDetails, CisScanResultDetailsDict


class GetCisScanResultDetailsResponse(SdkBaseModel):
    scan_result_details: Optional[list[CisScanResultDetails]] = Field(default=UNSET, alias="scanResultDetails")
    """The scan result details."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from a previous request that's used to retrieve the next page of results."""


class GetCisScanResultDetailsResponseDict(TypedDict):
    scan_result_details: NotRequired[list[CisScanResultDetailsDict]]
    next_token: NotRequired[str]
