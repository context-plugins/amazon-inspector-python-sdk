from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CodeSecurityResource(SdkBaseModel):
    """Exactly one member is set."""

    project_id: Optional[str] = Field(default=UNSET, alias="projectId")
    """The unique identifier of the project in the code repository."""


class CodeSecurityResourceDict(TypedDict):
    project_id: NotRequired[str]
