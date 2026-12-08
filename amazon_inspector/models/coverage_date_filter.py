from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CoverageDateFilter(SdkBaseModel):
    start_inclusive: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startInclusive")
    """A timestamp representing the start of the time period to filter results by."""

    end_inclusive: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endInclusive")
    """A timestamp representing the end of the time period to filter results by."""


class CoverageDateFilterDict(TypedDict):
    start_inclusive: NotRequired[RFC3339DateTime]
    end_inclusive: NotRequired[RFC3339DateTime]
