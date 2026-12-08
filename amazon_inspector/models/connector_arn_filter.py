from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConnectorArnFilter(SdkBaseModel):
    comparison: Literal["EQUALS"] = "EQUALS"
    """The comparison operator for the connector ARN filter."""

    value: str
    """The connector ARN value to filter by."""


class ConnectorArnFilterDict(TypedDict):
    comparison: Literal["EQUALS"]
    value: str
