from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding import Finding, FindingDict


class ListFindingsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use for paginating results that are returned in the response. Set the value of this parameter to null
    for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous
    request to continue listing results after the first page."""

    findings: Optional[list[Finding]] = UNSET
    """Contains details on the findings in your environment."""


class ListFindingsResponseDict(TypedDict):
    next_token: NotRequired[str]
    findings: NotRequired[list[FindingDict]]
