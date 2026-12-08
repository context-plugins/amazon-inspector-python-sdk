from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class RepositoryAggregationResponse(SdkBaseModel):
    repository: str
    """The name of the repository associated with the findings."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The ID of the Amazon Web Services account associated with the findings."""

    cloud_provider: Optional[str] = Field(default=UNSET, alias="cloudProvider")
    """The cloud service provider associated with this repository aggregation. Valid values: AWS – Findings from Amazon
    Web Services resources. AZURE – Findings from Microsoft Azure resources."""

    cloud_partition: Optional[str] = Field(default=UNSET, alias="cloudPartition")
    """The cloud infrastructure partition associated with this repository aggregation. Valid values: aws – Amazon Web
    Services commercial Regions. aws-cn – Amazon Web Services China Regions. aws-us-gov – Amazon Web Services GovCloud
    (US) Regions. AzureCloud – Azure commercial Regions."""

    cloud_region: Optional[str] = Field(default=UNSET, alias="cloudRegion")
    """The cloud Region associated with this repository aggregation. The value format depends on the cloud provider: An
    Amazon Web Services Region, such as us-east-1. An Azure region, such as eastus."""

    cloud_org_id: Optional[str] = Field(default=UNSET, alias="cloudOrgId")
    """The cloud organization ID for the repository aggregation."""

    cloud_account_id: Optional[str] = Field(default=UNSET, alias="cloudAccountId")
    """The cloud account ID for the repository aggregation."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")
    affected_images: Optional[int] = Field(default=UNSET, alias="affectedImages")
    """The number of container images impacted by the findings."""


class RepositoryAggregationResponseDict(TypedDict):
    repository: str
    account_id: NotRequired[str]
    cloud_provider: NotRequired[str]
    cloud_partition: NotRequired[str]
    cloud_region: NotRequired[str]
    cloud_org_id: NotRequired[str]
    cloud_account_id: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
    affected_images: NotRequired[int]
