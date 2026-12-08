from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateGitLabSelfManagedIntegrationDetail(SdkBaseModel):
    instance_url: str = Field(alias="instanceUrl")
    """The URL of the self-managed GitLab instance."""

    access_token: str = Field(alias="accessToken")
    """The personal access token used to authenticate with the self-managed GitLab instance."""


class CreateGitLabSelfManagedIntegrationDetailDict(TypedDict):
    instance_url: str
    access_token: str
