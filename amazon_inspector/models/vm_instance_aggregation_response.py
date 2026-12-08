from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class VmInstanceAggregationResponse(SdkBaseModel):
    resource_id: str = Field(alias="resourceId")
    """The resource ID for the VM instance."""

    cloud_provider: Optional[str] = Field(default=UNSET, alias="cloudProvider")
    """The cloud service provider associated with this VM instance aggregation. Valid values: AWS – Findings from Amazon
    Web Services resources. AZURE – Findings from Microsoft Azure resources."""

    cloud_account_id: Optional[str] = Field(default=UNSET, alias="cloudAccountId")
    """The cloud account ID for the VM instance aggregation."""

    cloud_partition: Optional[str] = Field(default=UNSET, alias="cloudPartition")
    """The cloud infrastructure partition associated with this VM instance aggregation. Valid values: aws – Amazon Web
    Services commercial Regions. aws-cn – Amazon Web Services China Regions. aws-us-gov – Amazon Web Services GovCloud
    (US) Regions. AzureCloud – Azure commercial Regions."""

    cloud_region: Optional[str] = Field(default=UNSET, alias="cloudRegion")
    """The cloud Region associated with this VM instance aggregation. The value format depends on the cloud provider: An
    Amazon Web Services Region, such as us-east-1. An Azure region, such as eastus."""

    cloud_org_id: Optional[str] = Field(default=UNSET, alias="cloudOrgId")
    """The cloud organization ID for the VM instance aggregation."""

    vm_image_reference: Optional[str] = Field(default=UNSET, alias="vmImageReference")
    """The VM image reference for the VM instance."""

    operating_system: Optional[str] = Field(default=UNSET, alias="operatingSystem")
    """The operating system of the VM instance."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags attached to the VM instance."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account ID associated with the VM instance."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")
    network_findings: Optional[int] = Field(default=UNSET, alias="networkFindings")
    """The number of network findings for the VM instance. This field applies only to Amazon Web Services resources."""

    exploit_available_active_findings_count: Optional[int] = Field(
        default=UNSET, alias="exploitAvailableActiveFindingsCount"
    )
    """The number of active findings with an exploit available for the VM instance."""

    fix_available_active_findings_count: Optional[int] = Field(default=UNSET, alias="fixAvailableActiveFindingsCount")
    """The number of active findings with a fix available for the VM instance."""


class VmInstanceAggregationResponseDict(TypedDict):
    resource_id: str
    cloud_provider: NotRequired[str]
    cloud_account_id: NotRequired[str]
    cloud_partition: NotRequired[str]
    cloud_region: NotRequired[str]
    cloud_org_id: NotRequired[str]
    vm_image_reference: NotRequired[str]
    operating_system: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    account_id: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
    network_findings: NotRequired[int]
    exploit_available_active_findings_count: NotRequired[int]
    fix_available_active_findings_count: NotRequired[int]
