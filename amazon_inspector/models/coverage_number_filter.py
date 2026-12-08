from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoverageNumberFilter(SdkBaseModel):
    upper_inclusive: Optional[int] = Field(default=UNSET, alias="upperInclusive")
    """The upper inclusive for the coverage number.&gt;"""

    lower_inclusive: Optional[int] = Field(default=UNSET, alias="lowerInclusive")
    """The lower inclusive for the coverage number."""


class CoverageNumberFilterDict(TypedDict):
    upper_inclusive: NotRequired[int]
    lower_inclusive: NotRequired[int]
