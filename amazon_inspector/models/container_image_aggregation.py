from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_filter import DateFilter, DateFilterDict
from .number_filter import NumberFilter, NumberFilterDict
from .string_filter import StringFilter, StringFilterDict


class ContainerImageAggregation(SdkBaseModel):
    resource_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="resourceIds")
    """The resource IDs to aggregate findings for."""

    image_digests: Optional[list[StringFilter]] = Field(default=UNSET, alias="imageDigests")
    """The image digests to aggregate findings for."""

    repositories: Optional[list[StringFilter]] = UNSET
    """The image repositories to aggregate findings for."""

    registries: Optional[list[StringFilter]] = UNSET
    """The image registries to aggregate findings for."""

    architectures: Optional[list[StringFilter]] = UNSET
    """The image architectures to aggregate findings for."""

    image_tags: Optional[list[StringFilter]] = Field(default=UNSET, alias="imageTags")
    """The image tags to aggregate findings for."""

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

    last_in_use_at: Optional[list[DateFilter]] = Field(default=UNSET, alias="lastInUseAt")
    """The last in-use timestamps to aggregate findings for."""

    in_use_count: Optional[list[NumberFilter]] = Field(default=UNSET, alias="inUseCount")
    """The in-use counts to aggregate findings for."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """The order to sort results by. Valid values are ASC and DESC."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """The value to sort results by. Specify a field name from the aggregation response, such as CRITICAL, HIGH, or
    ALL."""


class ContainerImageAggregationDict(TypedDict):
    resource_ids: NotRequired[list[StringFilterDict]]
    image_digests: NotRequired[list[StringFilterDict]]
    repositories: NotRequired[list[StringFilterDict]]
    registries: NotRequired[list[StringFilterDict]]
    architectures: NotRequired[list[StringFilterDict]]
    image_tags: NotRequired[list[StringFilterDict]]
    cloud_providers: NotRequired[list[StringFilterDict]]
    cloud_partitions: NotRequired[list[StringFilterDict]]
    cloud_regions: NotRequired[list[StringFilterDict]]
    cloud_org_ids: NotRequired[list[StringFilterDict]]
    cloud_account_ids: NotRequired[list[StringFilterDict]]
    last_in_use_at: NotRequired[list[DateFilterDict]]
    in_use_count: NotRequired[list[NumberFilterDict]]
    sort_order: NotRequired[str]
    sort_by: NotRequired[str]
