from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AwsConfigConnectorArnFilter(SdkBaseModel):
    comparison: Literal["EQUALS"] = "EQUALS"
    """The comparison operator for the Amazon Web Services Config connector ARN filter."""

    value: str
    """The Amazon Web Services Config connector ARN value to filter by."""


class AwsConfigConnectorArnFilterDict(TypedDict):
    comparison: Literal["EQUALS"]
    value: str
