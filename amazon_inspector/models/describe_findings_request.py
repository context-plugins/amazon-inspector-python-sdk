from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.locale import LocaleOrStr


class DescribeFindingsRequest(SdkBaseModel):
    finding_arns: list[str] = Field(alias="findingArns")
    """The ARN that specifies the finding that you want to describe."""

    locale: Optional[LocaleOrStr] = UNSET
    """The locale into which you want to translate a finding description, recommendation, and the short description that
    identifies the finding."""


class DescribeFindingsRequestDict(TypedDict):
    finding_arns: list[str]
    locale: NotRequired[LocaleOrStr]
