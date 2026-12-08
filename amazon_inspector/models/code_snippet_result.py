from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_line import CodeLine, CodeLineDict
from .suggested_fix import SuggestedFix, SuggestedFixDict


class CodeSnippetResult(SdkBaseModel):
    finding_arn: Optional[str] = Field(default=UNSET, alias="findingArn")
    """The ARN of a finding that the code snippet is associated with."""

    start_line: Optional[int] = Field(default=UNSET, alias="startLine")
    """The line number of the first line of a code snippet."""

    end_line: Optional[int] = Field(default=UNSET, alias="endLine")
    """The line number of the last line of a code snippet."""

    code_snippet: Optional[list[CodeLine]] = Field(default=UNSET, alias="codeSnippet")
    """Contains information on the retrieved code snippet."""

    suggested_fixes: Optional[list[SuggestedFix]] = Field(default=UNSET, alias="suggestedFixes")
    """Details of a suggested code fix."""


class CodeSnippetResultDict(TypedDict):
    finding_arn: NotRequired[str]
    start_line: NotRequired[int]
    end_line: NotRequired[int]
    code_snippet: NotRequired[list[CodeLineDict]]
    suggested_fixes: NotRequired[list[SuggestedFixDict]]
