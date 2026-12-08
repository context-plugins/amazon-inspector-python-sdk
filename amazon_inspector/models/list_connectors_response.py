from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector import Connector, ConnectorDict


class ListConnectorsResponse(SdkBaseModel):
    items: list[Connector]
    """A list of connectors."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token. If this value is not null, there are additional results available. Use this token in the
    nextToken parameter of a subsequent request to retrieve the next page of results."""


class ListConnectorsResponseDict(TypedDict):
    items: list[ConnectorDict]
    next_token: NotRequired[str]
