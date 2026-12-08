from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_snippet_error import CodeSnippetError, CodeSnippetErrorDict
from .code_snippet_result import CodeSnippetResult, CodeSnippetResultDict


class BatchGetCodeSnippetResponse(SdkBaseModel):
    code_snippet_results: Optional[list[CodeSnippetResult]] = Field(default=UNSET, alias="codeSnippetResults")
    """The retrieved code snippets associated with the provided finding ARNs."""

    errors: Optional[list[CodeSnippetError]] = UNSET
    """Any errors Amazon Inspector encountered while trying to retrieve the requested code snippets."""


class BatchGetCodeSnippetResponseDict(TypedDict):
    code_snippet_results: NotRequired[list[CodeSnippetResultDict]]
    errors: NotRequired[list[CodeSnippetErrorDict]]
