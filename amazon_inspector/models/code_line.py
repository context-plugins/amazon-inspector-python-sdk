from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CodeLine(SdkBaseModel):
    content: str
    """The content of a line of code"""

    line_number: int = Field(alias="lineNumber")
    """The line number that a section of code is located at."""


class CodeLineDict(TypedDict):
    content: str
    line_number: int
