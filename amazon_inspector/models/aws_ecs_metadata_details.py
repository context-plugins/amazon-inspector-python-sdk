from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AwsEcsMetadataDetails(SdkBaseModel):
    details_group: str = Field(alias="detailsGroup")
    """The details group information for a task in a cluster."""

    task_definition_arn: str = Field(alias="taskDefinitionArn")
    """The task definition ARN."""


class AwsEcsMetadataDetailsDict(TypedDict):
    details_group: str
    task_definition_arn: str
