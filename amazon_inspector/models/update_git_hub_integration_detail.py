from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateGitHubIntegrationDetail(SdkBaseModel):
    code: str
    """The authorization code received from GitHub to update the integration."""

    installation_id: str = Field(alias="installationId")
    """The installation ID of the GitHub App associated with the integration."""


class UpdateGitHubIntegrationDetailDict(TypedDict):
    code: str
    installation_id: str
