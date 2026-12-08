from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class Ec2InstanceAggregationResponse(SdkBaseModel):
    instance_id: str = Field(alias="instanceId")
    """The Amazon EC2 instance ID."""

    ami: Optional[str] = UNSET
    """The Amazon Machine Image (AMI) of the Amazon EC2 instance."""

    operating_system: Optional[str] = Field(default=UNSET, alias="operatingSystem")
    """The operating system of the Amazon EC2 instance."""

    instance_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="instanceTags")
    """The tags attached to the instance."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account for the Amazon EC2 instance."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")
    network_findings: Optional[int] = Field(default=UNSET, alias="networkFindings")
    """The number of network findings for the Amazon EC2 instance."""


class Ec2InstanceAggregationResponseDict(TypedDict):
    instance_id: str
    ami: NotRequired[str]
    operating_system: NotRequired[str]
    instance_tags: NotRequired[dict[str, str]]
    account_id: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
    network_findings: NotRequired[int]
