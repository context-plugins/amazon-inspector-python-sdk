from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class ImageLayerAggregationResponse(SdkBaseModel):
    repository: str
    """The repository the layer resides in."""

    resource_id: str = Field(alias="resourceId")
    """The resource ID of the container image layer."""

    layer_hash: str = Field(alias="layerHash")
    """The layer hash."""

    account_id: str = Field(alias="accountId")
    """The ID of the Amazon Web Services account that owns the container image hosting the layer image."""

    cloud_provider: Optional[str] = Field(default=UNSET, alias="cloudProvider")
    """The cloud service provider associated with this image layer aggregation. Valid values: AWS – Findings from Amazon
    Web Services resources. AZURE – Findings from Microsoft Azure resources."""

    cloud_account_id: Optional[str] = Field(default=UNSET, alias="cloudAccountId")
    """The cloud account ID for the image layer aggregation."""

    cloud_org_id: Optional[str] = Field(default=UNSET, alias="cloudOrgId")
    """The cloud organization ID for the image layer aggregation."""

    cloud_region: Optional[str] = Field(default=UNSET, alias="cloudRegion")
    """The cloud Region associated with this image layer aggregation. The value format depends on the cloud provider: An
    Amazon Web Services Region, such as us-east-1. An Azure region, such as eastus."""

    cloud_partition: Optional[str] = Field(default=UNSET, alias="cloudPartition")
    """The cloud infrastructure partition associated with this image layer aggregation. Valid values: aws – Amazon Web
    Services commercial Regions. aws-cn – Amazon Web Services China Regions. aws-us-gov – Amazon Web Services GovCloud
    (US) Regions. AzureCloud – Azure commercial Regions."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")


class ImageLayerAggregationResponseDict(TypedDict):
    repository: str
    resource_id: str
    layer_hash: str
    account_id: str
    cloud_provider: NotRequired[str]
    cloud_account_id: NotRequired[str]
    cloud_org_id: NotRequired[str]
    cloud_region: NotRequired[str]
    cloud_partition: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
