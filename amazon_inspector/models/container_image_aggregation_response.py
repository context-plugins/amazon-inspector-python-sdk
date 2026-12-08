from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class ContainerImageAggregationResponse(SdkBaseModel):
    resource_id: str = Field(alias="resourceId")
    """The resource ID for the container image."""

    cloud_provider: Optional[str] = Field(default=UNSET, alias="cloudProvider")
    """The cloud service provider associated with this container image aggregation. Valid values: AWS – Findings from
    Amazon Web Services resources. AZURE – Findings from Microsoft Azure resources."""

    cloud_account_id: Optional[str] = Field(default=UNSET, alias="cloudAccountId")
    """The cloud account ID for the container image aggregation."""

    cloud_partition: Optional[str] = Field(default=UNSET, alias="cloudPartition")
    """The cloud infrastructure partition associated with this container image aggregation. Valid values: aws – Amazon
    Web Services commercial Regions. aws-cn – Amazon Web Services China Regions. aws-us-gov – Amazon Web Services
    GovCloud (US) Regions. AzureCloud – Azure commercial Regions."""

    cloud_region: Optional[str] = Field(default=UNSET, alias="cloudRegion")
    """The cloud Region associated with this container image aggregation. The value format depends on the cloud
    provider: An Amazon Web Services Region, such as us-east-1. An Azure region, such as eastus."""

    cloud_org_id: Optional[str] = Field(default=UNSET, alias="cloudOrgId")
    """The cloud organization ID for the container image aggregation."""

    image_digest: Optional[str] = Field(default=UNSET, alias="imageDigest")
    """The image digest for the container image."""

    repository: Optional[str] = UNSET
    """The repository for the container image."""

    registry: Optional[str] = UNSET
    """The registry for the container image."""

    architecture: Optional[str] = UNSET
    """The architecture of the container image."""

    image_tags: Optional[list[str]] = Field(default=UNSET, alias="imageTags")
    """The image tags attached to the container image."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account ID associated with the container image."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")
    last_in_use_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastInUseAt")
    """The last time the container image was in use."""

    in_use_count: Optional[int] = Field(default=UNSET, alias="inUseCount")
    """The number of times the container image is in use."""

    exploit_available_active_findings_count: Optional[int] = Field(
        default=UNSET, alias="exploitAvailableActiveFindingsCount"
    )
    """The number of active findings with an exploit available for the container image."""

    fix_available_active_findings_count: Optional[int] = Field(default=UNSET, alias="fixAvailableActiveFindingsCount")
    """The number of active findings with a fix available for the container image."""


class ContainerImageAggregationResponseDict(TypedDict):
    resource_id: str
    cloud_provider: NotRequired[str]
    cloud_account_id: NotRequired[str]
    cloud_partition: NotRequired[str]
    cloud_region: NotRequired[str]
    cloud_org_id: NotRequired[str]
    image_digest: NotRequired[str]
    repository: NotRequired[str]
    registry: NotRequired[str]
    architecture: NotRequired[str]
    image_tags: NotRequired[list[str]]
    account_id: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
    last_in_use_at: NotRequired[RFC3339DateTime]
    in_use_count: NotRequired[int]
    exploit_available_active_findings_count: NotRequired[int]
    fix_available_active_findings_count: NotRequired[int]
