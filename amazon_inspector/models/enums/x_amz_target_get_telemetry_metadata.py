from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetTelemetryMetadata(str, Enum):
    INSPECTOR_SERVICE_GET_TELEMETRY_METADATA = "InspectorService.GetTelemetryMetadata"

    __str__ = str.__str__


XAmzTargetGetTelemetryMetadataOrStr: TypeAlias = Annotated[
    XAmzTargetGetTelemetryMetadata | str, open_enum_validator(XAmzTargetGetTelemetryMetadata)
]
