from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cis_scan import CisScan, CisScanDict


class ListCisScansResponse(SdkBaseModel):
    scans: Optional[list[CisScan]] = UNSET
    """The CIS scans."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from a previous request that's used to retrieve the next page of results."""


class ListCisScansResponseDict(TypedDict):
    scans: NotRequired[list[CisScanDict]]
    next_token: NotRequired[str]
