from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CodeFilePath(SdkBaseModel):
    file_name: str = Field(alias="fileName")
    """The name of the file the code vulnerability was found in."""

    file_path: str = Field(alias="filePath")
    """The file path to the code that a vulnerability was found in."""

    start_line: int = Field(alias="startLine")
    """The line number of the first line of code that a vulnerability was found in."""

    end_line: int = Field(alias="endLine")
    """The line number of the last line of code that a vulnerability was found in."""


class CodeFilePathDict(TypedDict):
    file_name: str
    file_path: str
    start_line: int
    end_line: int
