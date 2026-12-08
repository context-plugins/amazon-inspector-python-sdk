from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_git_hub_integration_detail import UpdateGitHubIntegrationDetail, UpdateGitHubIntegrationDetailDict
from .update_git_lab_self_managed_integration_detail import (
    UpdateGitLabSelfManagedIntegrationDetail,
    UpdateGitLabSelfManagedIntegrationDetailDict,
)


class UpdateIntegrationDetails(SdkBaseModel):
    """Exactly one member is set."""

    gitlab_self_managed: Optional[UpdateGitLabSelfManagedIntegrationDetail] = Field(
        default=UNSET, alias="gitlabSelfManaged"
    )
    github: Optional[UpdateGitHubIntegrationDetail] = UNSET


class UpdateIntegrationDetailsDict(TypedDict):
    gitlab_self_managed: NotRequired[UpdateGitLabSelfManagedIntegrationDetailDict]
    github: NotRequired[UpdateGitHubIntegrationDetailDict]
