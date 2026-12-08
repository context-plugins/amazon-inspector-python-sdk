from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .telemetry_metadata import TelemetryMetadata, TelemetryMetadataDict


class GetTelemetryMetadataResponse(SdkBaseModel):
    telemetry_metadata: list[TelemetryMetadata] = Field(alias="telemetryMetadata")
    """Telemetry details."""


class GetTelemetryMetadataResponseDict(TypedDict):
    telemetry_metadata: list[TelemetryMetadataDict]
