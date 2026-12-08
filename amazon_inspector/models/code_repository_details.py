from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CodeRepositoryDetails(SdkBaseModel):
    project_name: Optional[str] = Field(default=UNSET, alias="projectName")
    """The name of the project in the code repository."""

    integration_arn: Optional[str] = Field(default=UNSET, alias="integrationArn")
    """The Amazon Resource Name (ARN) of the code security integration associated with the repository."""

    provider_type: Optional[str] = Field(default=UNSET, alias="providerType")
    """The type of repository provider (such as GitHub, GitLab, etc.)."""


class CodeRepositoryDetailsDict(TypedDict):
    project_name: NotRequired[str]
    integration_arn: NotRequired[str]
    provider_type: NotRequired[str]
