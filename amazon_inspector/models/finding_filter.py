from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict
from .enums.severity_finding_filter import SeverityFindingFilterOrStr
from .timestamp_range import TimestampRange, TimestampRangeDict


class FindingFilter(SdkBaseModel):
    agent_ids: Optional[list[str]] = Field(default=UNSET, alias="agentIds")
    """For a record to match a filter, one of the values that is specified for this data type property must be the exact
    match of the value of the agentId property of the Finding data type."""

    auto_scaling_groups: Optional[list[str]] = Field(default=UNSET, alias="autoScalingGroups")
    """For a record to match a filter, one of the values that is specified for this data type property must be the exact
    match of the value of the autoScalingGroup property of the Finding data type."""

    rule_names: Optional[list[str]] = Field(default=UNSET, alias="ruleNames")
    """For a record to match a filter, one of the values that is specified for this data type property must be the exact
    match of the value of the ruleName property of the Finding data type."""

    severities: Optional[list[SeverityFindingFilterOrStr]] = UNSET
    """For a record to match a filter, one of the values that is specified for this data type property must be the exact
    match of the value of the severity property of the Finding data type."""

    rules_package_arns: Optional[list[str]] = Field(default=UNSET, alias="rulesPackageArns")
    """For a record to match a filter, one of the values that is specified for this data type property must be the exact
    match of the value of the rulesPackageArn property of the Finding data type."""

    attributes: Optional[list[Attribute]] = UNSET
    """For a record to match a filter, the list of values that are specified for this data type property must be
    contained in the list of values of the attributes property of the Finding data type."""

    user_attributes: Optional[list[Attribute]] = Field(default=UNSET, alias="userAttributes")
    """For a record to match a filter, the value that is specified for this data type property must be contained in the
    list of values of the userAttributes property of the Finding data type."""

    creation_time_range: Optional[TimestampRange] = Field(default=UNSET, alias="creationTimeRange")


class FindingFilterDict(TypedDict):
    agent_ids: NotRequired[list[str]]
    auto_scaling_groups: NotRequired[list[str]]
    rule_names: NotRequired[list[str]]
    severities: NotRequired[list[SeverityFindingFilterOrStr]]
    rules_package_arns: NotRequired[list[str]]
    attributes: NotRequired[list[AttributeDict]]
    user_attributes: NotRequired[list[AttributeDict]]
    creation_time_range: NotRequired[TimestampRangeDict]
