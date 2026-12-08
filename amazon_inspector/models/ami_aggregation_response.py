from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class AmiAggregationResponse(SdkBaseModel):
    ami: str
    """The ID of the AMI that findings were aggregated for."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID for the AMI."""

    cloud_provider: Optional[str] = Field(default=UNSET, alias="cloudProvider")
    """The cloud service provider associated with this Amazon Machine Image (AMI) aggregation. Valid values: AWS –
    Findings from Amazon Web Services resources. AZURE – Findings from Microsoft Azure resources."""

    cloud_partition: Optional[str] = Field(default=UNSET, alias="cloudPartition")
    """The cloud infrastructure partition associated with this AMI aggregation. Valid values: aws – Amazon Web Services
    commercial Regions. aws-cn – Amazon Web Services China Regions. aws-us-gov – Amazon Web Services GovCloud (US)
    Regions. AzureCloud – Azure commercial Regions."""

    cloud_region: Optional[str] = Field(default=UNSET, alias="cloudRegion")
    """The cloud Region associated with this AMI aggregation. The value format depends on the cloud provider: An Amazon
    Web Services Region, such as us-east-1. An Azure region, such as eastus."""

    cloud_org_id: Optional[str] = Field(default=UNSET, alias="cloudOrgId")
    """The cloud organization ID for the AMI aggregation."""

    cloud_account_id: Optional[str] = Field(default=UNSET, alias="cloudAccountId")
    """The cloud account ID for the AMI aggregation."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")
    affected_instances: Optional[int] = Field(default=UNSET, alias="affectedInstances")
    """The IDs of Amazon EC2 instances using this AMI."""

    scan_source: Optional[str] = Field(default=UNSET, alias="scanSource")
    """The source of the scan that generated the findings for the Amazon Machine Image (AMI)."""


class AmiAggregationResponseDict(TypedDict):
    ami: str
    account_id: NotRequired[str]
    cloud_provider: NotRequired[str]
    cloud_partition: NotRequired[str]
    cloud_region: NotRequired[str]
    cloud_org_id: NotRequired[str]
    cloud_account_id: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
    affected_instances: NotRequired[int]
    scan_source: NotRequired[str]
