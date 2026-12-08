from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CodesnippetBatchgetRequest(SdkBaseModel):
    finding_arns: list[str] = Field(alias="findingArns")
    """An array of finding ARNs for the findings you want to retrieve code snippets from."""


class CodesnippetBatchgetRequestDict(TypedDict):
    finding_arns: list[str]
