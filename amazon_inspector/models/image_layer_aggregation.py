from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .string_filter import StringFilter, StringFilterDict


class ImageLayerAggregation(SdkBaseModel):
    repositories: Optional[list[StringFilter]] = UNSET
    """The repository associated with the container image hosting the layers."""

    resource_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="resourceIds")
    """The ID of the container image layer."""

    layer_hashes: Optional[list[StringFilter]] = Field(default=UNSET, alias="layerHashes")
    """The hashes associated with the layers."""

    cloud_providers: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudProviders")
    """The cloud providers to aggregate findings for. Valid values: AWS – Findings from Amazon Web Services resources.
    AZURE – Findings from Microsoft Azure resources."""

    cloud_account_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudAccountIds")
    """The cloud account IDs to aggregate findings for."""

    cloud_org_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudOrgIds")
    """The cloud organization IDs to aggregate findings for."""

    cloud_regions: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudRegions")
    """The cloud regions to aggregate findings for. The value format depends on the cloud provider: An Amazon Web
    Services Region, such as us-east-1. An Azure region, such as eastus."""

    cloud_partitions: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudPartitions")
    """The cloud partitions to aggregate findings for. Valid values: aws – Amazon Web Services commercial Regions.
    aws-cn – Amazon Web Services China Regions. aws-us-gov – Amazon Web Services GovCloud (US) Regions. AzureCloud –
    Azure commercial Regions."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """The order to sort results by."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """The value to sort results by."""


class ImageLayerAggregationDict(TypedDict):
    repositories: NotRequired[list[StringFilterDict]]
    resource_ids: NotRequired[list[StringFilterDict]]
    layer_hashes: NotRequired[list[StringFilterDict]]
    cloud_providers: NotRequired[list[StringFilterDict]]
    cloud_account_ids: NotRequired[list[StringFilterDict]]
    cloud_org_ids: NotRequired[list[StringFilterDict]]
    cloud_regions: NotRequired[list[StringFilterDict]]
    cloud_partitions: NotRequired[list[StringFilterDict]]
    sort_order: NotRequired[str]
    sort_by: NotRequired[str]
