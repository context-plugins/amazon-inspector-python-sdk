from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetTelemetryMetadataRequest(SdkBaseModel):
    assessment_run_arn: str = Field(alias="assessmentRunArn")
    """The ARN that specifies the assessment run that has the telemetry data that you want to obtain."""


class GetTelemetryMetadataRequestDict(TypedDict):
    assessment_run_arn: str
