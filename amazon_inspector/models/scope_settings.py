from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.project_selection_scope import ProjectSelectionScopeOrStr


class ScopeSettings(SdkBaseModel):
    project_selection_scope: Optional[ProjectSelectionScopeOrStr] = Field(default=UNSET, alias="projectSelectionScope")
    """The scope of projects to be selected for scanning within the integrated repositories. Setting the value to ALL
    applies the scope settings to all existing and future projects imported into Amazon Inspector."""


class ScopeSettingsDict(TypedDict):
    project_selection_scope: NotRequired[ProjectSelectionScopeOrStr]
