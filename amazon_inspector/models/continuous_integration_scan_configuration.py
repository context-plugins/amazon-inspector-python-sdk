from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.supported_event import SupportedEventOrStr


class ContinuousIntegrationScanConfiguration(SdkBaseModel):
    supported_events: list[SupportedEventOrStr] = Field(alias="supportedEvents")
    """The repository events that trigger continuous integration scans, such as pull requests or commits."""


class ContinuousIntegrationScanConfigurationDict(TypedDict):
    supported_events: list[SupportedEventOrStr]
