from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FindingsDetailsBatchGetRequest(SdkBaseModel):
    finding_arns: list[str] = Field(alias="findingArns")
    """A list of finding ARNs."""


class FindingsDetailsBatchGetRequestDict(TypedDict):
    finding_arns: list[str]
