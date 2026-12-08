from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vulnerability import Vulnerability, VulnerabilityDict


class SearchVulnerabilitiesResponse(SdkBaseModel):
    vulnerabilities: list[Vulnerability]
    """Details about the listed vulnerability."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination parameter to be used on the next list operation to retrieve more items."""


class SearchVulnerabilitiesResponseDict(TypedDict):
    vulnerabilities: list[VulnerabilityDict]
    next_token: NotRequired[str]
