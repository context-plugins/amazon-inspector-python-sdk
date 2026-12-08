from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.locale_inspector2_operations_api import LocaleInspector2OperationsApiOrStr


class DescribeExclusionsRequest(SdkBaseModel):
    exclusion_arns: list[str] = Field(alias="exclusionArns")
    """The list of ARNs that specify the exclusions that you want to describe."""

    locale: Optional[LocaleInspector2OperationsApiOrStr] = UNSET
    """The locale into which you want to translate the exclusion's title, description, and recommendation."""


class DescribeExclusionsRequestDict(TypedDict):
    exclusion_arns: list[str]
    locale: NotRequired[LocaleInspector2OperationsApiOrStr]
