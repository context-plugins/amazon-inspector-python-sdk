from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .resource_scan_metadata import ResourceScanMetadata, ResourceScanMetadataDict
from .scan_status import ScanStatus, ScanStatusDict


class CoveredResource(SdkBaseModel):
    resource_type: str = Field(alias="resourceType")
    """The type of the covered resource."""

    resource_id: str = Field(alias="resourceId")
    """The ID of the covered resource."""

    account_id: str = Field(alias="accountId")
    """The Amazon Web Services account ID of the covered resource."""

    scan_type: str = Field(alias="scanType")
    """The Amazon Inspector scan type covering the resource."""

    scan_status: Optional[ScanStatus] = Field(default=UNSET, alias="scanStatus")
    resource_metadata: Optional[ResourceScanMetadata] = Field(default=UNSET, alias="resourceMetadata")
    last_scanned_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastScannedAt")
    """The date and time the resource was last checked for vulnerabilities."""

    scan_mode: Optional[str] = Field(default=UNSET, alias="scanMode")
    """The scan method that is applied to the instance."""

    provider: Optional[str] = UNSET
    """The cloud provider of the covered resource."""

    provider_account_id: Optional[str] = Field(default=UNSET, alias="providerAccountId")
    """The cloud provider account ID of the covered resource."""

    provider_org_id: Optional[str] = Field(default=UNSET, alias="providerOrgId")
    """The cloud provider organization ID of the covered resource."""

    provider_region: Optional[str] = Field(default=UNSET, alias="providerRegion")
    """The cloud provider region of the covered resource."""

    provider_partition: Optional[str] = Field(default=UNSET, alias="providerPartition")
    """The cloud provider partition of the covered resource."""


class CoveredResourceDict(TypedDict):
    resource_type: str
    resource_id: str
    account_id: str
    scan_type: str
    scan_status: NotRequired[ScanStatusDict]
    resource_metadata: NotRequired[ResourceScanMetadataDict]
    last_scanned_at: NotRequired[RFC3339DateTime]
    scan_mode: NotRequired[str]
    provider: NotRequired[str]
    provider_account_id: NotRequired[str]
    provider_org_id: NotRequired[str]
    provider_region: NotRequired[str]
    provider_partition: NotRequired[str]
