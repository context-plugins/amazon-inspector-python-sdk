from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_git_lab_self_managed_integration_detail import (
    CreateGitLabSelfManagedIntegrationDetail,
    CreateGitLabSelfManagedIntegrationDetailDict,
)


class CreateIntegrationDetail(SdkBaseModel):
    """Exactly one member is set."""

    gitlab_self_managed: Optional[CreateGitLabSelfManagedIntegrationDetail] = Field(
        default=UNSET, alias="gitlabSelfManaged"
    )


class CreateIntegrationDetailDict(TypedDict):
    gitlab_self_managed: NotRequired[CreateGitLabSelfManagedIntegrationDetailDict]
