from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_container_image_scan_configuration import (
    ConnectorContainerImageScanConfiguration,
    ConnectorContainerImageScanConfigurationDict,
)


class ConnectorScanConfiguration(SdkBaseModel):
    container_image_scanning: Optional[ConnectorContainerImageScanConfiguration] = Field(
        default=UNSET, alias="containerImageScanning"
    )


class ConnectorScanConfigurationDict(TypedDict):
    container_image_scanning: NotRequired[ConnectorContainerImageScanConfigurationDict]
