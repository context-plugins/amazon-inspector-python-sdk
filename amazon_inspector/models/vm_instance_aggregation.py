from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .map_filter import MapFilter, MapFilterDict
from .string_filter import StringFilter, StringFilterDict


class VmInstanceAggregation(SdkBaseModel):
    resource_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="resourceIds")
    """The resource IDs to aggregate findings for."""

    operating_systems: Optional[list[StringFilter]] = Field(default=UNSET, alias="operatingSystems")
    """The operating systems to aggregate findings for."""

    instance_tags: Optional[list[MapFilter]] = Field(default=UNSET, alias="instanceTags")
    """The instance tags to aggregate findings for."""

    vm_image_references: Optional[list[StringFilter]] = Field(default=UNSET, alias="vmImageReferences")
    """The VM image references to aggregate findings for."""

    cloud_providers: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudProviders")
    """The cloud providers to aggregate findings for. Valid values: AWS – Findings from Amazon Web Services resources.
    AZURE – Findings from Microsoft Azure resources."""

    cloud_partitions: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudPartitions")
    """The cloud partitions to aggregate findings for. Valid values: aws – Amazon Web Services commercial Regions.
    aws-cn – Amazon Web Services China Regions. aws-us-gov – Amazon Web Services GovCloud (US) Regions. AzureCloud –
    Azure commercial Regions."""

    cloud_regions: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudRegions")
    """The cloud regions to aggregate findings for. The value format depends on the cloud provider: An Amazon Web
    Services Region, such as us-east-1. An Azure region, such as eastus."""

    cloud_org_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudOrgIds")
    """The cloud organization IDs to aggregate findings for."""

    cloud_account_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudAccountIds")
    """The cloud account IDs to aggregate findings for."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """The order to sort results by. Valid values are ASC and DESC."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """The value to sort results by. Specify a field name from the aggregation response, such as CRITICAL, HIGH, ALL, or
    NETWORK_FINDINGS."""


class VmInstanceAggregationDict(TypedDict):
    resource_ids: NotRequired[list[StringFilterDict]]
    operating_systems: NotRequired[list[StringFilterDict]]
    instance_tags: NotRequired[list[MapFilterDict]]
    vm_image_references: NotRequired[list[StringFilterDict]]
    cloud_providers: NotRequired[list[StringFilterDict]]
    cloud_partitions: NotRequired[list[StringFilterDict]]
    cloud_regions: NotRequired[list[StringFilterDict]]
    cloud_org_ids: NotRequired[list[StringFilterDict]]
    cloud_account_ids: NotRequired[list[StringFilterDict]]
    sort_order: NotRequired[str]
    sort_by: NotRequired[str]
