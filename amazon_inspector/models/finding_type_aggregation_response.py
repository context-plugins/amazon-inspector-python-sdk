from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class FindingTypeAggregationResponse(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The ID of the Amazon Web Services account associated with the findings."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")
    exploit_available_count: Optional[int] = Field(default=UNSET, alias="exploitAvailableCount")
    """The number of findings that have an exploit available."""

    fix_available_count: Optional[int] = Field(default=UNSET, alias="fixAvailableCount")
    """Details about the number of fixes."""

    cloud_provider: Optional[str] = Field(default=UNSET, alias="cloudProvider")
    """The cloud service provider associated with this finding type aggregation. Valid values: AWS – Findings from
    Amazon Web Services resources. AZURE – Findings from Microsoft Azure resources."""

    cloud_account_id: Optional[str] = Field(default=UNSET, alias="cloudAccountId")
    """The cloud account ID for the finding type aggregation."""

    cloud_org_id: Optional[str] = Field(default=UNSET, alias="cloudOrgId")
    """The cloud organization ID for the finding type aggregation."""

    cloud_region: Optional[str] = Field(default=UNSET, alias="cloudRegion")
    """The cloud Region associated with this finding type aggregation. The value format depends on the cloud provider:
    An Amazon Web Services Region, such as us-east-1. An Azure region, such as eastus."""

    cloud_partition: Optional[str] = Field(default=UNSET, alias="cloudPartition")
    """The cloud infrastructure partition associated with this finding type aggregation. Valid values: aws – Amazon Web
    Services commercial Regions. aws-cn – Amazon Web Services China Regions. aws-us-gov – Amazon Web Services GovCloud
    (US) Regions. AzureCloud – Azure commercial Regions."""


class FindingTypeAggregationResponseDict(TypedDict):
    account_id: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
    exploit_available_count: NotRequired[int]
    fix_available_count: NotRequired[int]
    cloud_provider: NotRequired[str]
    cloud_account_id: NotRequired[str]
    cloud_org_id: NotRequired[str]
    cloud_region: NotRequired[str]
    cloud_partition: NotRequired[str]
