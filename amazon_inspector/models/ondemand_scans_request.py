from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OndemandScansRequest(SdkBaseModel):
    resource_id: str = Field(alias="resourceId")
    """The ID of the resource whose on-demand scans are being listed."""

    resource_type: Literal["AMI"] = Field(default="AMI", alias="resourceType")
    """The type of the resource whose on-demand scans are being listed."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single page of the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token from a previous response used to retrieve the next page of results."""


class OndemandScansRequestDict(TypedDict):
    resource_id: str
    resource_type: Literal["AMI"]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
