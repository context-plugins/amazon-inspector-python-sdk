from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.locale_describe_rules_packages_request import LocaleDescribeRulesPackagesRequestOrStr


class DescribeRulesPackagesRequest(SdkBaseModel):
    rules_package_arns: list[str] = Field(alias="rulesPackageArns")
    """The ARN that specifies the rules package that you want to describe."""

    locale: Optional[LocaleDescribeRulesPackagesRequestOrStr] = UNSET
    """The locale that you want to translate a rules package description into."""


class DescribeRulesPackagesRequestDict(TypedDict):
    rules_package_arns: list[str]
    locale: NotRequired[LocaleDescribeRulesPackagesRequestOrStr]
