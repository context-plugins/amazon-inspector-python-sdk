from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateGitLabSelfManagedIntegrationDetail(SdkBaseModel):
    auth_code: str = Field(alias="authCode")
    """The authorization code received from the self-managed GitLab instance to update the integration."""


class UpdateGitLabSelfManagedIntegrationDetailDict(TypedDict):
    auth_code: str
