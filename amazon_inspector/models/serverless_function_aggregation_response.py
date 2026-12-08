from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class ServerlessFunctionAggregationResponse(SdkBaseModel):
    resource_id: str = Field(alias="resourceId")
    """The resource ID for the serverless function."""

    cloud_provider: Optional[str] = Field(default=UNSET, alias="cloudProvider")
    """The cloud service provider associated with this serverless function aggregation. Valid values: AWS – Findings
    from Amazon Web Services resources. AZURE – Findings from Microsoft Azure resources."""

    cloud_account_id: Optional[str] = Field(default=UNSET, alias="cloudAccountId")
    """The cloud account ID for the serverless function aggregation."""

    cloud_partition: Optional[str] = Field(default=UNSET, alias="cloudPartition")
    """The cloud infrastructure partition associated with this serverless function aggregation. Valid values: aws –
    Amazon Web Services commercial Regions. aws-cn – Amazon Web Services China Regions. aws-us-gov – Amazon Web Services
    GovCloud (US) Regions. AzureCloud – Azure commercial Regions."""

    cloud_region: Optional[str] = Field(default=UNSET, alias="cloudRegion")
    """The cloud Region associated with this serverless function aggregation. The value format depends on the cloud
    provider: An Amazon Web Services Region, such as us-east-1. An Azure region, such as eastus."""

    cloud_org_id: Optional[str] = Field(default=UNSET, alias="cloudOrgId")
    """The cloud organization ID for the serverless function aggregation."""

    function_name: Optional[str] = Field(default=UNSET, alias="functionName")
    """The name of the serverless function."""

    runtime: Optional[str] = UNSET
    """The runtime of the serverless function."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags attached to the serverless function."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account ID associated with the serverless function."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")
    last_modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedAt")
    """The date and time the serverless function was last modified."""

    exploit_available_active_findings_count: Optional[int] = Field(
        default=UNSET, alias="exploitAvailableActiveFindingsCount"
    )
    """The number of active findings with an exploit available for the serverless function."""

    fix_available_active_findings_count: Optional[int] = Field(default=UNSET, alias="fixAvailableActiveFindingsCount")
    """The number of active findings with a fix available for the serverless function."""


class ServerlessFunctionAggregationResponseDict(TypedDict):
    resource_id: str
    cloud_provider: NotRequired[str]
    cloud_account_id: NotRequired[str]
    cloud_partition: NotRequired[str]
    cloud_region: NotRequired[str]
    cloud_org_id: NotRequired[str]
    function_name: NotRequired[str]
    runtime: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    account_id: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
    last_modified_at: NotRequired[RFC3339DateTime]
    exploit_available_active_findings_count: NotRequired[int]
    fix_available_active_findings_count: NotRequired[int]
