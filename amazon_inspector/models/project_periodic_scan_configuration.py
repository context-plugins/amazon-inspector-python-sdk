from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_set_category import RuleSetCategoryOrStr


class ProjectPeriodicScanConfiguration(SdkBaseModel):
    frequency_expression: Optional[str] = Field(default=UNSET, alias="frequencyExpression")
    """The schedule expression for periodic scans, in cron format, applied to the project."""

    rule_set_categories: Optional[list[RuleSetCategoryOrStr]] = Field(default=UNSET, alias="ruleSetCategories")
    """The categories of security rules applied during periodic scans for the project."""


class ProjectPeriodicScanConfigurationDict(TypedDict):
    frequency_expression: NotRequired[str]
    rule_set_categories: NotRequired[list[RuleSetCategoryOrStr]]
