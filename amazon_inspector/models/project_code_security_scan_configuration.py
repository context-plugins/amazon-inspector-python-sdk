from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .project_continuous_integration_scan_configuration import (
    ProjectContinuousIntegrationScanConfiguration,
    ProjectContinuousIntegrationScanConfigurationDict,
)
from .project_periodic_scan_configuration import ProjectPeriodicScanConfiguration, ProjectPeriodicScanConfigurationDict


class ProjectCodeSecurityScanConfiguration(SdkBaseModel):
    periodic_scan_configurations: Optional[list[ProjectPeriodicScanConfiguration]] = Field(
        default=UNSET, alias="periodicScanConfigurations"
    )
    """The periodic scan configurations applied to the project."""

    continuous_integration_scan_configurations: Optional[list[ProjectContinuousIntegrationScanConfiguration]] = Field(
        default=UNSET, alias="continuousIntegrationScanConfigurations"
    )
    """The continuous integration scan configurations applied to the project."""


class ProjectCodeSecurityScanConfigurationDict(TypedDict):
    periodic_scan_configurations: NotRequired[list[ProjectPeriodicScanConfigurationDict]]
    continuous_integration_scan_configurations: NotRequired[list[ProjectContinuousIntegrationScanConfigurationDict]]
