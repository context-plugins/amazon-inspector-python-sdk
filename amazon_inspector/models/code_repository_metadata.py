from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_repository_on_demand_scan import CodeRepositoryOnDemandScan, CodeRepositoryOnDemandScanDict
from .project_code_security_scan_configuration import (
    ProjectCodeSecurityScanConfiguration,
    ProjectCodeSecurityScanConfigurationDict,
)


class CodeRepositoryMetadata(SdkBaseModel):
    project_name: str = Field(alias="projectName")
    """The name of the project in the code repository."""

    integration_arn: Optional[str] = Field(default=UNSET, alias="integrationArn")
    """The Amazon Resource Name (ARN) of the code security integration associated with the repository."""

    provider_type: str = Field(alias="providerType")
    """The type of repository provider (such as GitHub, GitLab, etc.)."""

    provider_type_visibility: str = Field(alias="providerTypeVisibility")
    """The visibility setting of the repository (public or private)."""

    last_scanned_commit_id: Optional[str] = Field(default=UNSET, alias="lastScannedCommitId")
    """The ID of the last commit that was scanned in the repository."""

    scan_configuration: Optional[ProjectCodeSecurityScanConfiguration] = Field(default=UNSET, alias="scanConfiguration")
    on_demand_scan: Optional[CodeRepositoryOnDemandScan] = Field(default=UNSET, alias="onDemandScan")


class CodeRepositoryMetadataDict(TypedDict):
    project_name: str
    integration_arn: NotRequired[str]
    provider_type: str
    provider_type_visibility: str
    last_scanned_commit_id: NotRequired[str]
    scan_configuration: NotRequired[ProjectCodeSecurityScanConfigurationDict]
    on_demand_scan: NotRequired[CodeRepositoryOnDemandScanDict]
